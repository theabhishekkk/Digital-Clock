"""A resizable desktop clock built with tkinter. No packages to install.

Keys: H switches 12/24-hour time, T changes the theme, F toggles full screen, Esc leaves it.
"""

from __future__ import annotations

from datetime import datetime

THEMES = {
    "dark": {"page": "#0b0b0b", "tile": "#1c1c1e", "text": "#f5f5f5", "muted": "#9c9c9c", "accent": "#338ced"},
    "light": {"page": "#f4f4f2", "tile": "#ffffff", "text": "#191919", "muted": "#666666", "accent": "#257de0"},
}


def time_parts(now: datetime, use_24h: bool = False) -> list[tuple[str, str]]:
    """Return (label, value) pairs for the time tiles."""
    hour = now.strftime("%H" if use_24h else "%I")
    parts = [("Hours", hour), ("Minutes", f"{now:%M}"), ("Seconds", f"{now:%S}")]
    # Not strftime("%p"), which is empty in some languages.
    return parts if use_24h else [*parts, ("AM / PM", "AM" if now.hour < 12 else "PM")]


def date_text(now: datetime) -> str:
    return f"{now:%A}, {now.day} {now:%B} {now.year}"


def milliseconds_to_next_second(now: datetime) -> int:
    """Wait just past the next second, so the display neither drifts nor skips."""
    return 1000 - now.microsecond // 1000 + 5


class ClockApp:
    def __init__(self, root) -> None:
        import tkinter as tk

        self.tk, self.root = tk, root
        self.use_24h, self.theme, self.fullscreen = False, "dark", False
        root.title("Digital Clock")
        root.geometry("900x420")
        root.minsize(480, 260)
        self.tiles = tk.Frame(root)
        self.tiles.pack(expand=True, fill="both", padx=24, pady=(24, 8))
        self.date = tk.Label(root)
        self.date.pack(pady=(4, 6))
        self.help = tk.Label(root, text="H  12/24-hour     T  theme     F  full screen", font=("Segoe UI", 10))
        self.help.pack(pady=(0, 16))
        for key, action in (("h", self.toggle_hours), ("t", self.toggle_theme), ("f", self.toggle_fullscreen)):
            root.bind(f"<{key}>", action)
            root.bind(f"<{key.upper()}>", action)
        root.bind("<Escape>", lambda _e: self.set_fullscreen(False))
        root.bind("<Configure>", lambda e: self.resize() if e.widget is root else None)
        self.build()
        self.tick()

    def build(self) -> None:
        for child in self.tiles.winfo_children():
            child.destroy()
        c, self.values = THEMES[self.theme], []
        for w in (self.root, self.tiles):
            w.configure(bg=c["page"])
        self.date.configure(bg=c["page"], fg=c["text"])
        self.help.configure(bg=c["page"], fg=c["muted"])
        for column in range(4):
            self.tiles.columnconfigure(column, weight=0, uniform="")
        self.tiles.rowconfigure(0, weight=1)
        for column, (label, value) in enumerate(time_parts(datetime.now(), self.use_24h)):
            self.tiles.columnconfigure(column, weight=1, uniform="tile")
            tile = self.tk.Frame(self.tiles, bg=c["tile"])
            tile.grid(row=0, column=column, sticky="nsew", padx=6)
            number = self.tk.Label(tile, text=value, bg=c["tile"], fg=c["accent"] if column == 3 else c["text"])
            number.pack(expand=True)
            self.tk.Label(tile, text=label, bg=c["tile"], fg=c["muted"], font=("Segoe UI", 12)).pack(pady=(0, 14))
            self.values.append(number)
        self.resize()

    def resize(self) -> None:
        size = max(28, min(self.root.winfo_width() // 11, self.root.winfo_height() // 4))
        for number in self.values:
            number.configure(font=("Segoe UI", size, "bold"))
        self.date.configure(font=("Segoe UI", max(14, size // 3)))

    def tick(self) -> None:
        now = datetime.now()
        for number, (_label, value) in zip(self.values, time_parts(now, self.use_24h)):
            number.configure(text=value)
        self.date.configure(text=date_text(now))
        self.root.after(milliseconds_to_next_second(now), self.tick)

    def toggle_hours(self, _event=None) -> None:
        self.use_24h = not self.use_24h
        self.build()

    def toggle_theme(self, _event=None) -> None:
        self.theme = "light" if self.theme == "dark" else "dark"
        self.build()

    def toggle_fullscreen(self, _event=None) -> None:
        self.set_fullscreen(not self.fullscreen)

    def set_fullscreen(self, on: bool) -> None:
        self.fullscreen = on
        self.root.attributes("-fullscreen", on)


def main() -> None:
    import tkinter as tk

    root = tk.Tk()
    ClockApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
