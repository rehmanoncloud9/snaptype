"""About: identity, privacy promise, where to get help, author."""
from __future__ import annotations

import platform
import sys
import tkinter as tk
import webbrowser

from PIL import ImageTk

from snapcore import APP_NAME, VERSION, winutil

from .. import icons
from .. import theme as T
from ..theme import dp
from ..widgets import Button, Card, Pill, icon_label, label
from . import Page

AUTHOR = {
    "name": "Abdul Rehman",
    "role": "Python Developer",
    "linkedin": "www.linkedin.com/in/arehman-builds",
    "instagram": "rehmanoncloud9",
    "email": "relentlessrehman@gmail.com",
}
REPO = "https://github.com/rehmanoncloud9/snaptype"
PROMISES = (
    "Runs on your device. No account, no cloud, no network code.",
    "Typing is never recorded. Only the current word is held in memory.",
    "Your data is plain files you can open, back up or delete.",
)


def version_info() -> str:
    return f"{APP_NAME} {VERSION}\nPython {sys.version.split()[0]}\n{platform.platform()}"


class AboutPage(Page):
    def build(self):
        col = self.col
        hero = Card(col, pad_x=24, pad_y=14)
        hero.pack(fill="x")
        row = tk.Frame(hero.content, bg=hero.fill)
        row.pack(fill="x")
        self._logo = ImageTk.PhotoImage(icons.make_logo(dp(72)))
        tk.Label(row, image=self._logo, bg=hero.fill, bd=0).pack(side="left", padx=(0, dp(20)))
        info = tk.Frame(row, bg=hero.fill)
        info.pack(side="left", fill="x", expand=True)
        name = tk.Frame(info, bg=hero.fill)
        name.pack(anchor="w")
        label(name, "Snap", "display", T.CYAN, hero.fill).pack(side="left")
        label(name, "Type", "display", T.AMETHYST, hero.fill).pack(side="left")
        label(info, "Instant text expander for Windows. Type less, say more.", "body", T.TEXT_DIM, hero.fill).pack(
            anchor="w", pady=(dp(2), dp(10)))
        tags = tk.Frame(info, bg=hero.fill)
        tags.pack(anchor="w")
        Pill(tags, f"Version {VERSION}", T.CYAN, T.blend(T.CYAN, 0.10, T.PANEL), T.blend(T.CYAN, 0.4, T.PANEL),
             bg=hero.fill).pack(side="left")
        Pill(tags, "MIT licence", T.TEXT_DIM, T.PANEL_HOVER, T.BORDER, bg=hero.fill).pack(side="left", padx=dp(8))
        Button(row, text="Copy version info", icon="copy", variant="secondary", size="sm", bg=hero.fill,
               command=self._copy).pack(side="right", anchor="n")

        priv = Card(col, "Private by design", "lock")
        priv.pack(fill="x", pady=(dp(12), 0))
        for text in PROMISES:
            line = tk.Frame(priv.content, bg=priv.fill)
            line.pack(fill="x", pady=dp(3))
            icon_label(line, "check", 16, T.CYAN, priv.fill).pack(side="left", padx=(0, dp(10)))
            label(line, text, "body", T.TEXT_DIM, priv.fill).pack(side="left")

        help_ = Card(col, "Help and links", "info")
        help_.pack(fill="x", pady=(dp(12), 0))
        links = tk.Frame(help_.content, bg=help_.fill)
        links.pack(fill="x")
        for text, icon, fn in (
                ("GitHub", "external", lambda: self._open(REPO)),
                ("Report a problem", "external", lambda: self._open(f"{REPO}/issues/new")),
                ("Release notes", "external", lambda: self._open(f"{REPO}/releases")),
                ("Data folder", "folder", lambda: self._folder(self.app.data_dir)),
                ("Log file", "folder", lambda: self._folder(self.app.data_dir / "snaptype.log"))):
            Button(links, text=text, icon=icon, variant="secondary", size="sm", bg=help_.fill,
                   command=fn).pack(side="left", padx=(0, dp(8)))

        author = tk.Frame(col, bg=T.VOID)
        author.pack(fill="x", pady=(dp(12), dp(8)))
        av = tk.Canvas(author, width=dp(40), height=dp(40), bg=T.VOID, bd=0, highlightthickness=0)
        av.create_oval(1, 1, dp(40) - 1, dp(40) - 1, fill=T.PANEL_HOVER, outline=T.BORDER_STRONG)
        av.create_text(dp(20), dp(20), text="AR", font=T.font("small_b"), fill=T.CYAN)
        av.pack(side="left", padx=(0, dp(12)))
        who = tk.Frame(author, bg=T.VOID)
        who.pack(side="left")
        label(who, f"Made by {AUTHOR['name']}", "body_b", T.TEXT, T.VOID).pack(anchor="w")
        label(who, AUTHOR["role"], "small", T.TEXT_DIM, T.VOID).pack(anchor="w")
        for text, url in (("Email", f"mailto:{AUTHOR['email']}"),
                          ("Instagram", f"https://instagram.com/{AUTHOR['instagram']}"),
                          ("LinkedIn", f"https://{AUTHOR['linkedin']}")):
            Button(author, text=text, variant="ghost", size="sm", bg=T.VOID,
                   command=lambda u=url: self._open(u)).pack(side="right", padx=(dp(4), 0))

    def _open(self, url):
        try:
            webbrowser.open(url)
        except webbrowser.Error:
            self.app.toast("Couldn't open your browser.", "warn")

    def _folder(self, path):
        if not winutil.open_path(path):
            self.app.toast("Couldn't open that. It may not exist yet.", "warn")

    def _copy(self):
        self.app.root.clipboard_clear()
        self.app.root.clipboard_append(version_info())
        self.app.toast("Version info copied", "success")
