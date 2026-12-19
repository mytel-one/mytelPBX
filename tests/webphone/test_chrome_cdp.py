"""Disposable Chromium/DevTools client for authorized WebPhone verification."""

import json
from pathlib import Path
import os
import subprocess
import tempfile
import time
from urllib.parse import urlsplit
from urllib.request import build_opener, ProxyHandler

import websocket


DEFAULT_CHROME = Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")


class TestChrome:
    def __init__(self, executable=DEFAULT_CHROME, startup_timeout=18, extra_args=()):
        self.executable = Path(executable)
        self.startup_timeout = startup_timeout
        self.extra_args = tuple(extra_args)
        self.opener = build_opener(ProxyHandler({}))
        self.socket = None
        self.process = None
        self.profile = None
        self.serial = 0
        self.websockets = {}
        self.document_responses = []

    def __enter__(self):
        self.profile = tempfile.TemporaryDirectory(prefix="mytel-webphone-chrome-", ignore_cleanup_errors=True)
        try:
            arguments = [
                str(self.executable), "--headless", "--disable-background-networking",
                "--no-first-run", "--no-default-browser-check", "--remote-debugging-address=127.0.0.1",
                "--remote-debugging-port=0", "--disable-features=CalculateNativeWinOcclusion",
                "--window-size=1200,950", f"--user-data-dir={self.profile.name}",
                *self.extra_args, "about:blank",
            ]
            self.process = subprocess.Popen(
                arguments, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                creationflags=subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0,
            )
            port_file = Path(self.profile.name, "DevToolsActivePort")
            deadline = time.monotonic() + self.startup_timeout
            while time.monotonic() < deadline:
                if self.process.poll() is not None:
                    raise RuntimeError("Disposable Chrome stopped before DevTools was ready")
                try:
                    port = int(port_file.read_text(encoding="ascii").splitlines()[0])
                    with self.opener.open(f"http://127.0.0.1:{port}/json/list", timeout=1) as reply:
                        pages = json.load(reply)
                    page = next(item for item in pages if item.get("type") == "page")
                    endpoint = urlsplit(page["webSocketDebuggerUrl"])
                    if endpoint.scheme != "ws" or endpoint.hostname not in ("127.0.0.1", "localhost") or endpoint.port != port:
                        raise RuntimeError("Refused unexpected DevTools control endpoint")
                    self.socket = websocket.create_connection(
                        page["webSocketDebuggerUrl"], timeout=8, suppress_origin=True,
                        http_no_proxy=["localhost", "127.0.0.1"],
                    )
                    break
                except (FileNotFoundError, IndexError, ValueError, OSError, StopIteration,
                        websocket.WebSocketException):
                    time.sleep(0.12)
            if self.socket is None:
                raise TimeoutError("Chrome DevTools did not start")
            for method in ("Page.enable", "Runtime.enable", "Network.enable"):
                self.call(method)
            return self
        except BaseException:
            self.close()
            raise

    def _event(self, message):
        method = message.get("method")
        params = message.get("params", {})
        if method == "Network.webSocketCreated":
            url = urlsplit(params.get("url", ""))
            self.websockets[params["requestId"]] = {
                "scheme": url.scheme, "host": url.hostname, "port": url.port,
                "path": url.path, "status": None, "protocol": None,
            }
        elif method == "Network.webSocketHandshakeResponseReceived":
            entry = self.websockets.get(params.get("requestId"))
            if entry is not None:
                response = params.get("response", {})
                entry["status"] = response.get("status")
                entry["protocol"] = next((value for key, value in response.get("headers", {}).items()
                                          if key.lower() == "sec-websocket-protocol"), None)
        elif method == "Network.responseReceived" and params.get("type") == "Document":
            response = params.get("response", {})
            url = urlsplit(response.get("url", ""))
            self.document_responses.append({"host": url.hostname, "port": url.port,
                                            "path": url.path, "status": response.get("status"),
                                            "securityState": response.get("securityState")})
        # Deliberately discard frame data and headers other than the subprotocol.

    def call(self, method, params=None, timeout=12):
        self.serial += 1
        identifier = self.serial
        self.socket.settimeout(timeout)
        self.socket.send(json.dumps({"id": identifier, "method": method, "params": params or {}}))
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            self.socket.settimeout(max(0.05, deadline - time.monotonic()))
            message = json.loads(self.socket.recv())
            if message.get("id") == identifier:
                if "error" in message:
                    raise RuntimeError(f"DevTools rejected {method} (code {message['error'].get('code')})")
                return message.get("result", {})
            self._event(message)
        raise TimeoutError(f"DevTools timed out during {method}")

    def add_script(self, source):
        """Attach a test-only script before navigation."""
        return self.call("Page.addScriptToEvaluateOnNewDocument", {"source": source})

    def navigate(self, url, timeout=20):
        target = urlsplit(url)
        if target.scheme != "https" or not target.hostname or target.username or target.password:
            raise ValueError("Use a normal HTTPS WebPhone URL without user info")
        result = self.call("Page.navigate", {"url": url}, timeout)
        if result.get("errorText"):
            raise RuntimeError("Chrome navigation failed: " + result["errorText"])
        path = target.path or "/"
        self.wait(f"document.readyState === 'complete' && location.origin === {json.dumps(target.scheme + '://' + target.netloc)} "
                  f"&& location.pathname === {json.dumps(path)}", timeout)
        return self.eval("({ secure: window.isSecureContext, mediaDevices: !!navigator.mediaDevices })")

    def eval(self, expression, await_promise=False, timeout=15):
        result = self.call(
            "Runtime.evaluate",
            {"expression": expression, "returnByValue": True, "awaitPromise": await_promise,
             "userGesture": False},
            timeout,
        )
        if result.get("exceptionDetails"):
            # Avoid surfacing evaluated arguments or sensitive page content in errors.
            raise RuntimeError("Test browser expression failed")
        return result.get("result", {}).get("value")

    def wait(self, predicate, timeout=15, step=0.15):
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            try:
                value = self.eval(predicate, timeout=min(6, max(0.2, deadline - time.monotonic())))
                if value:
                    return value
            except (RuntimeError, websocket.WebSocketTimeoutException):
                pass
            time.sleep(step)
        raise TimeoutError("Expected WebPhone state did not appear")

    def set_input(self, selector, value):
        js = ("(() => { const input=document.querySelector(" + json.dumps(selector)
              + "); if (!(input instanceof HTMLInputElement) || input.disabled) return false; "
              "input.value=" + json.dumps(value) + "; "
              "input.dispatchEvent(new Event('input',{bubbles:true})); "
              "input.dispatchEvent(new Event('change',{bubbles:true})); return true;})()")
        if self.eval(js) is not True:
            raise RuntimeError("WebPhone input unavailable")

    def click(self, selector):
        coordinates = self.eval(
            "(() => { const element=document.querySelector(" + json.dumps(selector)
            + "); if (!element || element.disabled || !element.getClientRects().length) return null; "
              "element.scrollIntoView({block:'center',inline:'center'}); "
              "const box=element.getBoundingClientRect(); const x=box.x+box.width/2, y=box.y+box.height/2; "
              "const hit=document.elementFromPoint(x,y); "
              "return hit && (hit===element || element.contains(hit)) ? {x,y} : null;})()")
        if coordinates is None:
            raise RuntimeError("WebPhone control hidden, blocked, or disabled")
        self.call("Input.dispatchMouseEvent", {**coordinates, "type": "mouseMoved"})
        for event in ("mousePressed", "mouseReleased"):
            self.call("Input.dispatchMouseEvent",
                      {**coordinates, "type": event, "button": "left", "clickCount": 1})

    def websocket_statuses(self):
        # A lightweight no-op also drains event messages already queued at DevTools.
        self.eval("true")
        return [dict(entry) for entry in self.websockets.values()]

    def close(self):
        if self.socket is not None:
            try:
                self.call("Browser.close", timeout=2)
            except (OSError, RuntimeError, TimeoutError, websocket.WebSocketException):
                pass
            finally:
                self.socket.close()
                self.socket = None
        if self.process is not None:
            if self.process.poll() is None:
                try:
                    self.process.wait(timeout=4)
                except subprocess.TimeoutExpired:
                    self.process.terminate()
                    self.process.wait(timeout=6)
            self.process = None
        if self.profile is not None:
            self.profile.cleanup()
            self.profile = None

    def __exit__(self, *_):
        self.close()
