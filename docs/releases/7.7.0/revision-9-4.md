# MytelPBX 7.7.0 revision 9.4

The online entry point uses the [revision 9.4 release](https://github.com/mytel-one/mytelPBX/releases/tag/v7.7.0-r9.4). It installs [MytelDesk 1.2.2](https://github.com/mytel-one/MytelDesk/releases/tag/v1.2.2) in place of 1.2.0, from the Desk's new public home. The vendor packages, the offline image and the offline media are those of revision 9.2 and are unchanged.

## Changes

- The add-on pins MytelDesk 1.2.2: archive `myteldesk-1.2.2.tar.gz`, SHA256 `d7ff8d72f39f58a03d76e18918dab56da11741b50b366d698c004ac834c7ec2d`, source commit `a15f841cdf9a608e8a92e5ca0d7d722beedd1de4`, source tree `164745b8257407da0c859a3b6aa5f489ca824a8c`, repository `mytel-one/MytelDesk`. The two places that accept a repository for the Desk (`installer/install-myteldesk.py`, `scripts/collect-installer-media.py`) name that home. A Desk at 1.2.1 or 1.2.0 is an allowed upgrade source, as are 1.0.0 to 1.1.4.
- MytelDesk 1.2.1 sends one registration at sign-up, so the browser phone's log no longer shows `Connection error: REGISTER request already in progress`, and an operator's dashboard no longer asks for supervisor figures it is refused.
- MytelDesk 1.2.2 names the reason and its remedy when the browser refuses the microphone, where the panel used to show "in call" and an "end call" button while no call existed; it updates `i18next` to 26.7.2, which closes the moderate advisory GHSA-6jcc-5g8w-32mx that made the Desk repository's check fail.

## Verified results

| Check | Evidence |
| --- | --- |
| Desk archive | `myteldesk-1.2.2.tar.gz` built on Linux from commit `a15f841c` (SHA256 above); the 1.2.1 archive was built twice from its own commit and was byte for byte the same both times, so the builder is reproducible. 70 frontend Node tests, 23 browser tests, 277 installer tests, build and lint passed. |
| Desk on a real host | Upgraded through the Desk's own installer on an Issabel 5 host with Asterisk 20.12.0 (1.2.1, then 1.2.2): 16 passing doctor checks; three sign-ins without an error line and without a refused request; a call that Asterisk sends to the browser, and a browser-to-browser call made on the on-screen keypad, both with two-way audio; the refused-microphone case shows the reason and keeps the call button. |
| Add-on suite | 727 Python tests passed with 125 skipped by their environment requirements (Windows). |
| Installer bundle | `mytelpbx-bundle-7.7.0.tgz` built on Linux from a clean clone of commit `c65b55dec5fb1c74174caed3e7d7a21b817f4fd1` with `scripts/build-installer-bundle.sh`: 138 files, SHA256 `118f0b4f655599d32520cb56be6179d15b8255e33831a68d5222c468cabb1d40`, pinned in the bootstrap script; the bootstrap's own extraction validation, the bundle's internal checksums and `derive-native.py --check` pass on the built bundle, which carries the Desk pin above. |

## Not verified in this revision

- The fresh online install of this revision was not re-run on a lab host. The Desk archive and installer were exercised on the existing host named above, and the add-on's suite covers the pin, the upgrade sources and the bundle handling.
- The Desk was run live on Asterisk 20.12.0 before this revision was published. After publication the released Desk archive was installed from the public address on fresh Issabel 5 lab machines with Asterisk 18.23.1 and 20.12.0 and passed the call tests there; the Desk's release record of 1.2.2 has the evidence. Asterisk 16 and 22 are covered by the installer's automated tests only.
- The offline image and the offline media were not rebuilt. They still carry MytelDesk 1.1.4 with the revision 9.2 bundle they were built with; combining the revision 9.4 bundle with that media is refused by the Desk pin check, as designed.
