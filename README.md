<div align="center">

<img src="docs/screenshots/dashboard.png" alt="SnapType dashboard" width="760">

# SnapType

**Type less. Say more.** Instant text expander for Windows: type `omw`, get *on my way*, in any app.

Fully local. No cloud, no account, no subscription.

[![Latest release](https://img.shields.io/github/v/release/rehmanoncloud9/snaptype?color=00f1fd&label=release)](https://github.com/rehmanoncloud9/snaptype/releases/latest)
[![CI](https://github.com/rehmanoncloud9/snaptype/actions/workflows/ci.yml/badge.svg)](https://github.com/rehmanoncloud9/snaptype/actions/workflows/ci.yml)
[![Downloads](https://img.shields.io/github/downloads/rehmanoncloud9/snaptype/total?color=deb7ff)](https://github.com/rehmanoncloud9/snaptype/releases)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
![Platform: Windows](https://img.shields.io/badge/platform-Windows%2010%2F11-0078d4)
[![Website](https://img.shields.io/badge/website-get--snaptype.vercel.app-00f1fd)](https://get-snaptype.vercel.app)

[**Download**](https://github.com/rehmanoncloud9/snaptype/releases/latest/download/SnapType.exe) ·
[Website](https://get-snaptype.vercel.app) ·
[Features](#features) · [Screenshots](#screenshots) · [Privacy](SECURITY.md) · [Contributing](CONTRIBUTING.md)

</div>

---

## What it does

You type normally. SnapType watches in the background and expands short abbreviations into full phrases the instant you hit space, enter, or punctuation. Type `omw` and it becomes `on my way`. Type `ily` and it becomes `i love you`. Works in any app — Discord, WhatsApp, Notepad, your browser, anywhere you can type.

<div align="center"><img src="docs/demo.gif" alt="Typing omw and a space becomes on my way" width="420"></div>

---

## Features

- **Real-time expansion** — fires the instant you finish typing a shortcut
- **20 curated built-in shortcuts** out of the box, tagged by category (`gm`, `brb`, `ty`, `omw`, `idk`, and more)
- **Fully customizable** — add, edit, or delete your own abbreviation → phrase pairs
- **Undo** — press Backspace right after an expansion to get your abbreviation back (or use the undo hotkey)
- **Stats** — your most-used shortcuts, a 14-day activity chart and an estimate of the typing time you've saved
- **Per-app rules** — expand only in chosen apps, or everywhere except chosen apps
- **Safe by default** — skips password, sign-in and verification-code windows and password managers
- **Variables** — `{{date}}`, `{{time}}`, `{{datetime}}`, `{{day}}`, `{{clipboard}}`
- **Snooze** — pause expansion for a set number of minutes, auto-resumes
- **Launch on startup** — starts hidden in the tray at login and is expanding straight away
- **Try it box** — test an expansion right on the Dashboard, no other app needed
- **Shortcut recorder** — set your hotkeys by pressing them
- **Dark, high-DPI interface** — the "Obsidian Cyber-Glass" design system (see [DESIGN.md](DESIGN.md)), crisp at 100–200% scaling
- **System tray** — lives in the tray, out of your way
- **Import/export** — back up or share your shortcut list as a CSV

---

## A note on window tracking

SnapType checks which application is currently focused so that App Rules can work. This check happens entirely on your device — nothing is logged externally, nothing is sent anywhere. A short walkthrough ending in this explanation is shown the first time you launch the app.

---

## Screenshots

<table>
  <tr>
    <td><img src="docs/screenshots/snippets.png" alt="Snippets"></td>
    <td><img src="docs/screenshots/stats.png" alt="Stats"></td>
  </tr>
  <tr>
    <td><img src="docs/screenshots/rules.png" alt="App Rules"></td>
    <td><img src="docs/screenshots/settings.png" alt="Settings"></td>
  </tr>
</table>

<sub>Dashboard and Stats screenshots use sample numbers.</sub>

---

## Installation

**Easiest:** [download SnapType.exe](https://github.com/rehmanoncloud9/snaptype/releases/latest/download/SnapType.exe) and run it. See the [latest release](https://github.com/rehmanoncloud9/snaptype/releases/latest) for release notes and the SHA-256 checksum.

**From source** (Python 3.10+):

```bash
pip install -r requirements.txt
python snaptype.py
```

> **Windows note:** SnapType runs without administrator rights. Windows only blocks it from typing into apps that are themselves running as Administrator; to expand there, run SnapType as Administrator too.

---

## Build a standalone .exe

No Python required on the target machine.

```bash
pip install -r requirements-dev.txt
python build.py --test
```

Output: `dist/SnapType.exe` and its `.sha256`. For an installer, compile
`installer/snaptype.iss` with Inno Setup.

---

## How to use

1. Launch the app and read the short welcome
2. Open **Snippets** and add your own abbreviation → phrase pairs, or use the built-in defaults
3. SnapType starts expanding immediately (switch this off in Settings if you prefer to press **Start** yourself)
4. Type anywhere. Not sure it works? Click the **Try it here** box on the Dashboard and type `omw` + space

### Hotkeys

| Action | Default |
|--------|---------|
| Toggle on/off | `Ctrl+Shift+S` (click **Change** in Settings and press a new combination) |
| Undo last expansion | `Backspace` right after it, or `Ctrl+Shift+U` (customizable) |
| Switch page | `Ctrl+1` … `Ctrl+6` |
| Search / new snippet | `Ctrl+F` / `Ctrl+N` |
| Save snippet from the text box | `Ctrl+Enter` |
| Quit | `Ctrl+Q`, or **Quit** in Settings, or the tray menu |

Shortcuts must include `Ctrl`, `Alt` or `Win` (function keys excepted) so they can never fire while you type normally.

---

## App Rules

Control which apps SnapType works in:

- **All apps** — active everywhere (default)
- **Only in these apps** — active only in the apps on your list
- **Everywhere except these** — active everywhere but the apps on your list

A rule is a piece of text matched against the window title (capitals ignored), so `Word` matches
"Report.docx - Word". Switch to your target app and come back: the **Add an app** panel shows the
last window you used with a suggested rule. Removing a rule offers **Undo**.
(In "Only in these apps" mode an empty list means SnapType still works everywhere, and the page says so.)

---

## Data and Privacy

Everything is stored locally in `%APPDATA%\SnapType` (older versions used `~/.snaptype`; it is migrated automatically). Saves are atomic and a `.bak` of the last good file is kept. No data leaves your machine. See [SECURITY.md](SECURITY.md).

---

## Project structure

```
snaptype.py       — entry point (DPI, single instance, error reporting)
snapui/           — the Tk interface: theme tokens, icons, widgets, dialogs, pages
snapcore/         — engine, storage, config, snippets, hotkeys, stats (GUI-free, tested)
tests/            — pytest suite (core logic runs anywhere; UI smoke tests need a display)
build.py          — PyInstaller build (icon, version info, SHA-256)
installer/        — Inno Setup script
.github/          — CI and release workflows
```

## Troubleshooting

- **Nothing expands:** use the **Try it here** box on the Dashboard first. If it works there but not in another app, that app is probably running as Administrator, so run SnapType as Administrator too. Check the tray icon and status pill say *Active*; check App Rules mode; check the window isn't a sign-in/password window (Settings → Expansion).
- **Logs:** `%APPDATA%\SnapType\snaptype.log`.
- **Antivirus warning:** keyboard-hooking apps are often flagged; verify the SHA-256 or build from source.

---

## Contributing

Issues and pull requests are welcome. Start with [CONTRIBUTING.md](CONTRIBUTING.md); good first issues are labelled. If SnapType saves you typing, a star helps others find it.

---

## Website

Screenshots, an FAQ and the privacy details are at
[get-snaptype.vercel.app](https://get-snaptype.vercel.app).
You can also read more [about the project](https://get-snaptype.vercel.app/about.html)
and [my other projects](https://get-snaptype.vercel.app/projects.html).

---

## Why I built this

I wanted a faster way to type common phrases across every app I use, without paying for a subscription tool. SnapType is my own take on the text-expander category (in the spirit of tools like TextExpander, aText, or Espanso), built from scratch.

---

## Built by

**Abdul Rehman**

- LinkedIn: [linkedin.com/in/arehman-builds](https://www.linkedin.com/in/arehman-builds)
- Instagram: [@rehmanoncloud9](https://instagram.com/rehmanoncloud9)
- Email: relentlessrehman@gmail.com

---

## License

MIT — do whatever you want with it.

---

## Fonts (optional)

The design calls for **Inter** and **Geist Mono**. They aren't part of Windows, so SnapType falls back to
Segoe UI Variable and Cascadia Mono / Consolas. To get the exact look, drop the font files into
`snapui/assets/fonts/` (see the README there); `build.py` bundles them automatically.
