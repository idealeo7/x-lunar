# Xinema

**Xinema** is a lightweight anime, movie, and series browser for Windows and Android, with a locally bundled interface and network-filtering features.

[**Download releases**](https://github.com/idealeo7/xinema/releases) · [Report a bug](https://github.com/idealeo7/xinema/issues)

## Downloads

Use the official [GitHub Releases page](https://github.com/idealeo7/xinema/releases) for available builds. Downloadable installers are only available when a release includes them.

## Features

### Browse and discover
- Browse anime, movies, and series from the main navigation.
- Search for titles.
- Browse movie and series categories and genres where available.
- Save titles to the app's library.

### Playback and network filtering
- Uses the configured CinemaOS playback provider.
- Filters known advertising and tracker requests while allowing configured playback-provider hosts.
- The Windows app denies pop-up windows and restricts top-level navigation.
- The app interface is bundled locally; streaming still requires an internet connection and depends on external providers.

### Personalization
- Customize available accent colors and interface effects.
- Manage saved titles and cache controls in Settings where available.

### Windows desktop
- Native desktop wrapper written in Rust using Tao and Wry/WebView2.
- Press **F11** to toggle borderless full-screen mode; press F11 again to return to windowed mode.
- The interface is bundled into the desktop executable.

### Android
- Touch-friendly navigation and settings.
- Network-filtering rules designed to leave configured stream-provider hosts accessible.

## How to use

1. Open the [Releases page](https://github.com/idealeo7/xinema/releases).
2. Download a Windows or Android build if one is attached to the latest release.
3. Open Xinema and browse or search for a title.
4. Open a title and start playback when a provider is available.
5. Use **Saved** and **Settings** to manage your library and preferences.

## Build the Windows desktop app

Requirements: a stable Rust toolchain and the Microsoft Edge WebView2 Runtime on Windows.

From the repository root:

```powershell
cd desktop
cargo build --release --locked
```

The executable is produced in the Cargo release output directory under `desktop/target/release`.

## Feedback

Report bugs or suggest improvements through [GitHub Issues](https://github.com/idealeo7/xinema/issues). Include your platform, steps to reproduce the issue, and the result you expected.

Xinema is an independent project. Availability and playback quality depend on external providers and their services.
