# MytelPBX 7.7.0 revision 9.3

The online entry point uses the [revision 9.3 release](https://github.com/mytel-one/mytelPBX/releases/tag/v7.7.0-r9.3). It installs [MytelDesk 1.2.0](https://github.com/DashSaman/MytelDesk/releases/tag/v1.2.0) in place of 1.1.4. The vendor packages, the offline image and the offline media are those of revision 9.2 and are unchanged.

## Changes

- The add-on pins MytelDesk 1.2.0: archive `myteldesk-1.2.0.tar.gz`, SHA256 `84e3b04b1031c45b878b2ee2452309c9013d9c7a4d254a51e55145a53d8d4397`, source commit `84a164f6ba33b8d9b1a16ee91717c3ad68fb4619`, source tree `48507adfc7d9c224306198ad66ba021663c1891f`. A Desk at 1.1.4 is an allowed upgrade source, as are 1.0.0 to 1.1.3.
- MytelDesk 1.2.0 makes the browser phone work on stock Issabel endpoints. At sign-in the Desk reads the endpoint Asterisk loaded and, without an administrator, provisions a browser-only extension for WebRTC; gives a number that a desk phone or a mobile app also registers a companion endpoint; restores plain media on a shared extension that was made WebRTC-ready first, also while no browser is open; never reports a failed PBX write or apply as success; and hangs up the call of a closed browser tab. Its installer prints one line per doctor check, accepts Asterisk 16, 18, 20 and 22, and upgrades a 1.1.0-era Desk in place with `--adopt-legacy`.
- The Desk installer's doctor now checks what the browser phone needs, and an install stops while they do not hold: `/etc/asterisk/pjsip_custom.conf` present, included and writable by the `asterisk` user; the Desk Manager account's `command` write class; the `101` WebSocket upgrade of `/MytellDesk/sip-ws` through Apache; write access of the Desk database account to the `asterisk` schema.

## Verified results

| Check | Evidence |
| --- | --- |
| Desk archive | `myteldesk-1.2.0.tar.gz` downloaded from the public release through the GitHub API is byte for byte the archive built from commit `84a164f`; its SHA256 is the pinned value. |
| Desk tests | 1,379 backend tests passed on Linux; 277 installer tests; 70 frontend Node tests and 19 browser tests. |
| Desk on a real host | The pinned archive was deployed on an existing Issabel 5 host with Asterisk 20.12.0 through the Desk's own installer: adoption of a 1.1.0-era installation, `myteldesk rollback` back to it, adoption again, a normal upgrade, an idempotent re-run, and 15 passing doctor checks. With a real Chrome: four consecutive browser-to-browser calls in both directions with two-way audio, an Asterisk-originated inbound call, a trunk outbound call that was answered, automatic provisioning of a plain extension and of one pinned to UDP, the shared-number scenario end to end, and a page closed in mid-call. |
| Add-on suite | 725 Python tests passed with 125 skipped by their environment requirements (Windows). |
| Installer bundle | `mytelpbx-bundle-7.7.0.tgz` built on Linux from a clean clone of commit `b8c3a4b5db7ad7a27e25e51764f2367ed62a3d75` with `scripts/build-installer-bundle.sh`: 138 files, SHA256 `3d496dd98a498f3153da25248eb2669c1a25193d3c4b6141b536cb295bad5b1d`, pinned in the bootstrap script; the bundle carries the Desk pin above. |

## Not verified in this revision

- The fresh online install of this revision was not re-run on a lab host. The Desk archive and the Desk installer were exercised on the existing host named above, and the add-on's suite covers the pin, the upgrade sources and the bundle handling.
- The offline image and the offline media were not rebuilt. They still carry MytelDesk 1.1.4 with the revision 9.2 bundle they were built with; combining the revision 9.3 bundle with that media is refused by the Desk pin check, as designed.
- Asterisk 16, 18 and 22 are accepted by the Desk installer and covered by its tests; the live run was on Asterisk 20.12.0.
