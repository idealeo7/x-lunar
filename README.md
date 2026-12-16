# Xinema

Anime, movie and series browser. The same web app ships as an Android APK and a Windows .exe.

## What's in this repo

| Path | What it is |
| --- | --- |
| `web/public/` | The web app (HTML, JS, CSS, icons). Both builds use it. |
| `web/adblock/` | Shared ad-block lists used by both builds (see below). |
| `base/Xinema-32.apk` | The original Android build. Its native code (`MainActivity`, the native `AdBlocker`, Capacitor plugins) is kept; only the web files are swapped. |
| `scripts/repack_apk.py` | Swaps the web app and block lists into `base/Xinema-32.apk`. |
| `desktop/` | Windows build: a Rust window (tao + wry, WebView2) that serves `web/public` from inside the .exe. |
| `desktop/strict-hosts.txt` | Windows-only extra blocks (trackers, analytics, extra ad networks). |
| `.github/workflows/build-apk.yml` | Builds, aligns and signs the APK. Output: artifact `Xinema-33`. |
| `.github/workflows/build-exe.yml` | Builds `Xinema.exe` on Windows. Output: artifact `Xinema-windows`. |

Both workflows run on pushes to `apk-build-33` and can be run by hand from the Actions tab.

## Ad blocking

Both builds use the same allow-list. A host on the allow-list is never blocked, so the stream servers keep working.

**Android APK (lenient).** The native `AdBlocker` reads these files from the app's assets:
- `adblock-hosts.txt`: hosts to block (suffix match, so `example.com` also blocks `ads.example.com`).
- `adblock-allow.txt`: hosts that are never blocked. Wins over the block list.
- `adblock-external.txt`: sites the user can open in the external browser when they tap them.

**Windows .exe (strict).** Blocks more than the APK:
- Every sub-request (scripts, iframes, images, XHR) to a host on `adblock-hosts.txt` or `desktop/strict-hosts.txt`, unless the host is allowed. Blocked requests get a 403.
- All popups and `window.open` calls are denied.
- Top-level navigation is only allowed to the app and to allowed stream hosts. Ad redirects are stopped.

Editing: change the lists in `web/adblock/` and `desktop/strict-hosts.txt`, then rebuild. One host per line, `#` for comments.

Limits:
- Blocking is by host name. An ad served from a host that isn't on a list gets through.
- If a stream stops loading, add the host it loads from to `web/adblock/adblock-allow.txt` (and check it isn't blocked by a list entry).
- The Windows build needs WebView2, which is preinstalled on Windows 10 (current updates) and Windows 11.

## Downloads

Every build is published on the repo's **Releases** page as a direct download, with no zip:
- `apk-N` release: `Xinema-33.apk` (Android).
- `exe-N` release: `Xinema-33.exe` (Windows).

## Building

**APK.** Push to `apk-build-33`, or run the "Build APK" workflow by hand. Signing uses these repository secrets:
- `KEYSTORE_BASE64`: the release keystore, base64-encoded.
- `KEYSTORE_PASSWORD`, `KEY_ALIAS`, `KEY_PASSWORD`.

If `KEYSTORE_BASE64` is missing, the build signs with a temporary key and shows a warning. That APK installs, but Android won't update an install made with your release key.

**Windows.** Push to `apk-build-33`, or run "Build Windows EXE" by hand. The .exe is `desktop/target/release/Xinema.exe` on the runner, uploaded as the `Xinema-windows` artifact.

Locally, the APK can be rebuilt with `python3 scripts/repack_apk.py base/Xinema-32.apk web unsigned.apk` and then aligned and signed with `zipalign` and `apksigner`.

## Player and servers

- Stream servers sit behind a **Servers** button. The list opens when you tap it.
- Movies and series pick their genre from a row of chips.
- The app icon and loading animation use the silver moon mark.
- On Android the launcher name is "Xinema " (the trailing space keeps the APK's resource layout valid).

## Known issues

- The in-app update check (`web/public/update.js`) still points at `idealeo9/x-lunar`, expects `Xinema-32.apk`, and the app's build number is 9. Update it before relying on the update prompt.
