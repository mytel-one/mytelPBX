"""Real Chrome layout, existing UI events and mocked SIP sign-in/call session checks."""
import argparse
import base64
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import sys
import threading


class Handler(SimpleHTTPRequestHandler):
    def log_message(self, *_):
        pass

    def do_GET(self):
        if self.path == '/vendor/jssip.min.js':
            data = Path(__file__).with_name('mock_sip.js').read_bytes()
            self.send_response(200)
            self.send_header('Content-Type', 'text/javascript; charset=utf-8')
            self.send_header('Content-Length', str(len(data)))
            self.end_headers()
            self.wfile.write(data)
            return
        return super().do_GET()


def screen(browser, url):
    browser.call('Page.navigate', {'url': url})
    browser.wait("document.readyState === 'complete' && !!window.MYTEL_WEBPHONE", 15)
    browser.eval('document.fonts.ready.then(() => true)', await_promise=True)


def capture(browser, path):
    image = browser.call('Page.captureScreenshot', {'format': 'png', 'captureBeyondViewport': False})
    path.write_bytes(base64.b64decode(image['data']))


def layout(browser, width, height, visible_selector):
    result = browser.eval("""(() => {
        const root = document.documentElement;
        const visible = element => !!element.getClientRects().length;
        const controls = [...document.querySelectorAll('button,input,select')].filter(visible);
        return {
            width: root.clientWidth, documentWidth: root.scrollWidth,
            viewport: window.innerWidth, allVisibleTargets: controls.every(el => {
                const r = el.getBoundingClientRect();
                return r.height >= 43 && r.width >= 43 && r.left >= -.5 && r.right <= window.innerWidth + .5;
            }), font: document.fonts.check('600 16px Vazirmatn'),
            hidden: document.querySelector('""" + visible_selector + """').classList.contains('hidden'),
            lang: root.lang, direction: root.dir, total: controls.length,
            keypad: getComputedStyle(document.getElementById('dialPad')).direction
        };
    })()""")
    assert result['viewport'] == width and result['documentWidth'] <= result['width'] + 1, result
    assert result['allVisibleTargets'] and not result['hidden'], result
    assert result['font'] and result['direction'] == 'rtl' and result['lang'] == 'fa' and result['keypad'] == 'ltr', result
    print(f'PASS viewport {width}x{height} {visible_selector}: {result["total"]} visible controls, no horizontal overflow')


def run(root, evidence, helper):
    sys.path.insert(0, str(helper.parent))
    from test_chrome_cdp import TestChrome
    evidence.mkdir(parents=True, exist_ok=True)
    with ThreadingHTTPServer(('127.0.0.1', 0), partial(Handler, directory=str(root))) as server:
        threading.Thread(target=server.serve_forever, daemon=True).start()
        url = f'http://127.0.0.1:{server.server_port}/index.html'
        try:
            for width, height in [(1366, 768), (390, 844), (320, 640)]:
                with TestChrome() as browser:
                    browser.call('Emulation.setDeviceMetricsOverride', {
                        'width': width, 'height': height, 'deviceScaleFactor': 1, 'mobile': width < 500
                    })
                    screen(browser, url)
                    browser.wait("!document.querySelector('#loginCard').classList.contains('hidden')")
                    layout(browser, width, height, '#loginCard')
                    capture(browser, evidence / f'login-{width}.png')
                    # Persian one-digit login, normal browser validation and after-success persistence.
                    browser.set_input('#inExt', '۱')
                    assert browser.eval("document.getElementById('inExt').value === '1'")
                    browser.set_input('#inSecret', 'fixture-only')
                    browser.click('#btnConnect')
                    browser.wait("document.querySelector('#regBadge').classList.contains('on')")
                    assert browser.eval("window.__phoneTest.registrations.length === 1 && window.__phoneTest.registrations[0].startsWith('sip:1@')")
                    layout(browser, width, height, '#phoneUI')
                    capture(browser, evidence / f'dialer-{width}.png')
                    assert browser.eval("window.__phoneTest.calls.length === 0")
                    browser.eval('window.__phoneTest.beforeReload = true')
                    browser.call('Page.reload')
                    browser.wait("!!window.__phoneTest && !window.__phoneTest.beforeReload && document.querySelector('#regBadge').classList.contains('on')")
                    assert browser.eval("window.__phoneTest.registrations.length === 1 && window.__phoneTest.registrations[0].startsWith('sip:1@')")
                    print(f'PASS persisted one-digit extension reconnect at {width}px')
                    browser.set_input('#dialInput', '۳۰۱')
                    assert browser.eval("document.querySelector('#dialInput').value === '301'")
                    browser.click('#btnErase')
                    assert browser.eval("document.querySelector('#dialInput').value === '30'")
                    browser.click('#dialPad button[data-d="2"]')
                    browser.click('#btnCall')
                    browser.wait("!document.querySelector('#callPanel').classList.contains('hidden')")
                    assert browser.eval("window.__phoneTest.calls.length === 1 && window.__phoneTest.calls[0].startsWith('sip:302@')")
                    browser.click('#btnMute')
                    assert browser.eval("window.__phoneTest.session.muted && document.querySelector('#btnMute').getAttribute('aria-pressed') === 'true'")
                    browser.click('#btnMute')
                    browser.click('#btnHold')
                    assert browser.eval("window.__phoneTest.session.held && document.querySelector('#btnHold').getAttribute('aria-pressed') === 'true'")
                    browser.click('#btnHold')
                    browser.click('#btnHang')
                    browser.wait("document.querySelector('#callPanel').classList.contains('hidden')")
                    # No calls or network outside loopback; simulate an incoming event from a test extension.
                    browser.eval('window.scrollTo(0,document.documentElement.scrollHeight)')
                    browser.eval("window.__phoneTest.incoming('123')")
                    browser.wait("!document.querySelector('#incomingBar').classList.contains('hidden')")
                    layout(browser, width, height, '#incomingBar')
                    if width < 500:
                        assert browser.eval("document.querySelector('#callPanel').getBoundingClientRect().top < document.querySelector('.dialer').getBoundingClientRect().top")
                        assert browser.eval("(() => { const r=document.querySelector('#btnAccept').getBoundingClientRect(); return r.top >= 0 && r.bottom <= innerHeight; })()")
                    browser.eval('window.scrollTo(0,0)')
                    capture(browser, evidence / f'incoming-{width}.png')
                    browser.click('#btnAccept')
                    assert browser.eval("window.__phoneTest.session.isEstablished()")
                    browser.click('#btnHang')
                    browser.click('#btnHistory')
                    assert browser.eval("document.querySelector('#histPanel').classList.contains('hidden') && document.querySelector('#btnHistory').getAttribute('aria-expanded') === 'false'")
                    browser.click('#btnHistory')
                    browser.click('#btnClearHist')
                    assert browser.eval("document.querySelector('#histList .empty') !== null && document.querySelector('#btnClearHist').disabled")
                    browser.click('.mt-phone-theme-toggle')
                    assert browser.eval("document.documentElement.getAttribute('data-mt-theme') === 'dark'")
                    browser.eval('new Promise(resolve => setTimeout(() => resolve(true), 220))', await_promise=True)
                    layout(browser, width, height, '#phoneUI')
                    browser.eval('window.scrollTo(0,0)')
                    capture(browser, evidence / f'dark-{width}.png')
                    browser.click('#btnLogout')
                    assert browser.eval("!document.querySelector('#loginCard').classList.contains('hidden') && localStorage.getItem('mytel-phone.auth') === null")
                    print(f'PASS mock dial, mute, hold, answer, hangup, history, dark mode, logout at {width}px')
        finally:
            server.shutdown()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', type=Path)
    parser.add_argument('evidence', type=Path)
    parser.add_argument('--helper', type=Path, required=True)
    args = parser.parse_args()
    run(args.root.resolve(), args.evidence.resolve(), args.helper.resolve())
