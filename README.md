# Xinema

**Xinema** is a lightweight anime, movie, and series browser for Windows and Android, with an embedded interface and ad-blocking features.

[**Download the latest release**](https://github.com/idealeo7/xinema/releases/latest) · [Report a bug](https://github.com/idealeo7/xinema/issues)

## Downloads

Download the latest release assets from the [Releases page](https://github.com/idealeo7/xinema/releases/latest).

- **Windows:** `Xinema-pc.exe` — a portable single-file app for Windows 10/11; no installer is required.
- **Android:** `Xinema-android.apk` — install the APK from your downloaded file. Android may ask you to allow installation from that source.

Only download builds from the official Xinema repository.

## Features

The home-page hero branding is **Xinema**. On Windows, press **F11** to toggle full-screen mode.

### Browse and discover
- Browse **anime, movies, and series** from the main navigation.
- Search for titles.
- Filter movies and series with genre chips.
- Open the app's saved-title library.

### Playback and network protection
- Uses **CinemaOS** as the playback provider.
- Blocks known advertising and tracker requests while allowing configured playback-provider hosts.
- The Windows app blocks pop-up windows and restricts top-level navigation to the app and permitted provider hosts.
- The app interface is bundled locally, so the interface itself can open without downloading web files. **Streaming still requires an internet connection.**

### Personalization
- Customize available colors and accent colors.
- Change button style and motion effects.
- Manage saved titles and use the cache controls under **Settings → Data**.

### Windows desktop
- Native Windows window with a minimum size suited to smaller screens.
- Press **F11** to toggle borderless full-screen mode; press **F11** again to return to windowed mode.
- The web interface is bundled into the executable.

### Android
- Bottom navigation for the main sections.
- Touch-friendly layout and settings.
- Ad-blocking rules designed to leave configured stream-provider hosts accessible.

## How to use

1. Download the Windows `.exe` or Android `.apk` from the [latest release](https://github.com/idealeo7/xinema/releases/latest).
2. Open Xinema.
3. Search or browse anime, movies, and series.
4. Open a title and choose playback when available.
5. Use **Saved** to keep titles handy, and **Settings** to personalize the app.

## Building the Windows app from source

The Windows desktop wrapper is written in Rust and uses Tao and Wry/WebView2.

1. Install a current stable Rust toolchain.
2. On Windows, ensure the Microsoft Edge WebView2 Runtime is available.
3. From the repository root, run:

```powershell
cd desktop
cargo build --release --locked
```

The executable is generated in `desktop/target/release/Xinema.exe`.

## Feedback and issues

Found a bug or have a feature idea? [Open an issue](https://github.com/idealeo7/xinema/issues) and include:
- whether you're using Windows or Android,
- the steps to reproduce the problem,
- what you expected and what happened.

Xinema is an independent project. Availability and playback quality depend on external providers and their services.
