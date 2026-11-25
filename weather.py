import tkinter as tk
import weather_functions as student

FONT = "Segoe UI"
BACKGROUND = "#eef2f7"
CARD = "#ffffff"
BORDER = "#dbe2ea"
TEXT = "#1f2937"
MUTED = "#6b7280"
ERROR = "#dc2626"
HOT = "#ef4444"
THEMES = [(0, "#3b82f6"), (10, "#06b6d4"), (20, "#10b981"), (30, "#f59e0b")]

CARDS = [
    ("c_to_f", "🌡️", "Fahrenheit", "°F"),
    ("feels_like", "🍃", "Feels like", "°C"),
    ("clothing_advice", "👕", "What to wear", ""),
    ("weather_emoji", "🌤️", "Sky", ""),
]


def theme_color(temp):
    for limit, color in THEMES:
        if temp < limit:
            return color
    return HOT


def format_value(value, unit):
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return f"{value:.1f}{unit}"
    return str(value)


def run(function, *args):
    try:
        return function(*args), None
    except Exception as error:
        return None, error


class WeatherApp:
    def __init__(self, root):
        self.root = root
        self.temp = tk.IntVar(value=15)
        self.wind = tk.IntVar(value=10)
        self.rain = tk.BooleanVar(value=False)
        self.cards = {}
        root.title("Weather Dashboard")
        root.configure(bg=BACKGROUND)
        root.resizable(False, False)
        self.build_header()
        self.build_controls()
        self.build_cards()
        self.build_status()
        for variable in (self.temp, self.wind, self.rain):
            variable.trace_add("write", lambda *args: self.update())
        self.update()

    def make_panel(self, parent):
        return tk.Frame(parent, bg=CARD, padx=16, pady=12, highlightthickness=1, highlightbackground=BORDER)

    def build_header(self):
        self.header = tk.Frame(self.root, padx=24, pady=18)
        self.header.pack(fill="x")
        self.title_label = tk.Label(self.header, text="Weather Dashboard", font=(FONT, 20, "bold"), fg="white")
        self.title_label.pack(side="left")
        self.big_temp = tk.Label(self.header, font=(FONT, 28, "bold"), fg="white")
        self.big_temp.pack(side="right")

    def build_controls(self):
        panel = self.make_panel(self.root)
        panel.pack(fill="x", padx=20, pady=(16, 8))
        self.make_slider(panel, "Temperature (°C)", self.temp, -20, 45, 0)
        self.make_slider(panel, "Wind (km/h)", self.wind, 0, 100, 1)
        tk.Checkbutton(panel, text="🌧  Rain", variable=self.rain, font=(FONT, 12), bg=CARD, fg=TEXT,
                       activebackground=CARD, selectcolor=CARD).grid(row=0, column=2, rowspan=2, padx=(24, 0))

    def make_slider(self, parent, text, variable, low, high, row):
        tk.Label(parent, text=text, font=(FONT, 11), bg=CARD, fg=TEXT, width=16, anchor="w").grid(row=row, column=0, sticky="w")
        tk.Scale(parent, from_=low, to=high, orient="horizontal", variable=variable, length=360, font=(FONT, 10),
                 bg=CARD, fg=TEXT, troughcolor="#e5e7eb", activebackground="#9ca3af",
                 highlightthickness=0, bd=0, sliderrelief="flat").grid(row=row, column=1)

    def build_cards(self):
        row = tk.Frame(self.root, bg=BACKGROUND)
        row.pack(padx=14, pady=8)
        for name, icon, title, unit in CARDS:
            card = self.make_panel(row)
            card.configure(width=170, height=170)
            card.pack_propagate(False)
            card.pack(side="left", padx=6)
            tk.Label(card, text=icon, font=(FONT, 22), bg=CARD).pack()
            tk.Label(card, text=title.upper(), font=(FONT, 9, "bold"), fg=MUTED, bg=CARD).pack()
            value = tk.Label(card, bg=CARD, wraplength=140, justify="center")
            value.pack(expand=True)
            self.cards[name] = (value, unit)

    def build_status(self):
        self.status = tk.Label(self.root, font=(FONT, 10), bg=BACKGROUND, anchor="w", justify="left", wraplength=700)
        self.status.pack(fill="x", padx=22, pady=(4, 16))

    def update(self):
        temp = self.temp.get()
        wind = self.wind.get()
        color = theme_color(temp)
        for widget in (self.header, self.title_label, self.big_temp):
            widget.configure(bg=color)
        self.big_temp.configure(text=f"{temp}°C")
        results = {
            "c_to_f": run(student.c_to_f, temp),
            "feels_like": run(student.feels_like, temp, wind),
            "clothing_advice": run(student.clothing_advice, temp),
            "weather_emoji": run(student.weather_emoji, temp, self.rain.get()),
        }
        for name, (value, error) in results.items():
            self.show(name, value, error, color)
        self.show_status(results)

    def show(self, name, value, error, color):
        label, unit = self.cards[name]
        if error:
            label.configure(text=f"⚠ {type(error).__name__}", fg=ERROR, font=(FONT, 12, "bold"))
        elif value is None:
            label.configure(text=f"✏️ Write\n{name}()", fg=MUTED, font=(FONT, 11))
        else:
            label.configure(text=format_value(value, unit), fg=color, font=(FONT, 18, "bold"))

    def show_status(self, results):
        errors = [f"⚠ {name}() crashed: {type(error).__name__}: {error}" for name, (value, error) in results.items() if error]
        done = sum(1 for value, error in results.values() if value is not None and not error)
        if errors:
            self.status.configure(text="\n".join(errors), fg=ERROR)
        elif done == len(results):
            self.status.configure(text="🎉 All 4 functions work! Great job.", fg="#059669")
        else:
            self.status.configure(text=f"{done} of 4 functions done. Keep going!", fg=MUTED)


if __name__ == "__main__":
    window = tk.Tk()
    WeatherApp(window)
    window.mainloop()
