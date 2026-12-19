# WebPhone v1.2.0 verification

The responsive WebPhone was exercised in Chrome on Windows 11 with the actual Mytel application files. The telephony acceptance used an Asterisk 20.12.0 PBX and a temporarily registered WebRTC PJSIP account. The test peers offered PCMU media on loopback with generated tones only. The real PBX was used without dialling any customer, external trunk, or other subscriber's handset.

## UI regression

The browser harness ran a synthetic SIP peer at 1366×768, 390×844 and 320×640. Each run exercised login with a Persian one-digit extension, reload and reconnect, outgoing session, mute, hold, hangup, incoming answer, history, theme and logout. No horizontal overflow or undersized interactive controls were detected in these viewports. These are browser viewport tests.

## Real signalling and media

- Chrome verified the dedicated IP-SAN server certificate through the Windows current-user trust store. The browser reported a secure context and microphone availability without a certificate exception. The existing shared HTTPS certificate fingerprint stayed identical.
- Real SIP REGISTER completed over WSS with an HTTP 101 upgrade and the SIP WebSocket subprotocol. The single test contact was visible in Asterisk and was removed after the test.
- Two bounded Asterisk calls connected the WebRTC browser leg to an isolated PJSIP peer and an isolated chan_sip peer, respectively. Chrome reached connected ICE and DTLS in both.

| Leg | Tone from browser to peer | Tone from peer to browser |
| --- | --- | --- |
| PJSIP | 241 recognized 660 Hz RTP frames | 22/22 windows recognized 440 Hz from a browser MediaRecorder decode |
| SIP | 202 recognized 660 Hz RTP frames | 22/22 windows recognized 520 Hz from a browser MediaRecorder decode |

An actual browser-originated call to the PBX's built-in echo test reached Asterisk's Echo application. The decoded returned audio contained the original 660 Hz tone in 24 of 25 sample windows. Calls ended normally and the browser unregistered. These tests validate bidirectional synthetic audio through real SIP and WebRTC media paths. They did not use a physical handset or an external carrier.
