/* An isolated browser fixture. No socket is opened and no real extension is used. */
(function () {
    let audioContext;
    const fixtures = window.__phoneTest = { registrations: [], calls: [], mediaRequests: 0 };
    Object.defineProperty(navigator.mediaDevices, 'getUserMedia', {
        value: async () => {
            fixtures.mediaRequests++;
            audioContext ??= new AudioContext();
            return audioContext.createMediaStreamDestination().stream;
        }, configurable: true
    });
    class Emitter {
        constructor() { this.listeners = {}; }
        on(name, callback) { (this.listeners[name] ??= []).push(callback); }
        emit(name, event) { (this.listeners[name] || []).forEach(fn => fn(event)); }
    }
    class Session extends Emitter {
        constructor(peer) {
            super();
            this.remote_identity = { uri: { user: peer } };
            this.ended = false;
            this.established = false;
            this.muted = false;
            this.held = false;
            this._dialog = {};
            this.status = 4;
            this.dtmf = [];
        }
        isEnded() { return this.ended; }
        isEstablished() { return this.established && !this.ended; }
        isMuted() { return { audio: this.muted }; }
        isOnHold() { return { local: this.held, remote: false }; }
        mute() { this.muted = true; }
        unmute() { this.muted = false; }
        hold(_options, done) { this.held = true; this.emit('hold'); done(); }
        unhold(_options, done) { this.held = false; this.emit('unhold'); done(); }
        sendDTMF(digit) { this.dtmf.push(digit); }
        answer() {
            this.established = true;
            this.status = 9;
            this.emit('accepted');
            this.emit('confirmed');
        }
        terminate() {
            if (this.ended) return;
            this.ended = true;
            this.emit('ended', {});
        }
    }
    class UA extends Emitter {
        constructor(config) { super(); this.uri = String(config.uri); fixtures.ua = this; }
        start() {
            fixtures.registrations.push(this.uri);
            this.connected = true;
            this.emit('connected', {});
            this.emit('registered', {});
        }
        stop() { this.connected = false; }
        isConnected() { return this.connected; }
        isRegistered() { return this.connected; }
        call(uri) {
            fixtures.calls.push(uri);
            const session = fixtures.session = new Session(uri.split(':')[1].split('@')[0]);
            this.emit('newRTCSession', { originator: 'local', session });
            session.answer();
        }
    }
    fixtures.incoming = function (peer) {
        const session = fixtures.session = new Session(peer);
        fixtures.ua.emit('newRTCSession', { originator: 'remote', session });
    };
    window.JsSIP = { UA, WebSocketInterface: class { constructor(url) { this.url = url; } } };
})();
