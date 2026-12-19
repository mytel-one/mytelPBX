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

## Fresh installation acceptance — revision R9.7

Two separate KVM virtual machines with empty disks passed installation and authentication on Rocky Linux 8.10 and Asterisk 20.12.0. The online installation used the exact candidate bootstrap and checksum-pinned candidate bundle through its documented local bundle URL override, with public release dependencies. An inherited DAHDI hardware package contacted its firmware vendor during the online RPM transaction and recovered after a network retry. The sealed ISO installation ran without internet access; an external connectivity probe was unsuccessful inside that guest. Both completed the native installer and booted the installed OS.

| Post-install check | Online | Offline ISO |
| --- | --- | --- |
| Authenticated Persian administration panel | PASS | PASS |
| Dashboard WebPhone link and `/Phone/` over HTTPS | PASS | PASS |
| All nine installed and served WebPhone file hashes | PASS | PASS |
| `/MytellDesk/sip-ws` HTTP 101 SIP WebSocket | PASS | PASS |
| Asterisk, MariaDB, httpd, MytelDesk services | PASS | PASS |
| chan_sip and chan_pjsip modules running | PASS | PASS |
| MytelDesk 1.3.0 doctor checks | PASS | PASS |

The exact public installer bundle SHA-256 is `3f3088bbff7b3a29a772ba22392d792110b9d8d2c0cbb85557584260a4f08e9e`. Its producer source commit is `48968d8237bc8eebb4fe93ec91d31d5335ada084`. The bootstrap and ISO input source revision is `a94acf052653ca15a0967b2272e84118f8cbeaa6`. Subsequent commits contain test fixture isolation, screenshots and this verification record; the packaged files are unchanged. The private offline ISO is 3,716,939,776 bytes, SHA-256 `71f6fc21ff118dbbf0cc523ab7da71b011e9eba8d35e3a679f4af1d61d8399e1`. The complete BIOS cold installation passed and the exact image also reached its UEFI boot menu.
