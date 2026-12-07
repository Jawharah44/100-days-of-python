"""A dreamy beating heart, sized for Reels / TikTok / Stories.

SPACE = start (or restart)     ESC = quit
"""
import math
import random
import time
from tkinter import Canvas, Tk

# ---------- Change these! ----------
MESSAGE = ""
SMALL_TEXT = "made with python"
BPM = 60            
HEART_DOTS = 800    
FONT = "Snell Roundhand"
# -----------------------------------

WIDTH, HEIGHT = 450, 800
CENTER_X, CENTER_Y = WIDTH / 2, 340
SIZE = 10.5
BACKGROUND = "#14060c"
GATHER_SECONDS = 4  # how long the dots take to form the heart


def blend(color_a, color_b, amount):
    """Mix two hex colours. 0 gives color_a, 1 gives color_b."""
    a = [int(color_a[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(color_b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(round(x + (y - x) * amount) for x, y in zip(a, b))


def heart_point(angle):
    """The famous heart equation: one angle in, one point on the heart out."""
    x = 16 * math.sin(angle) ** 3
    y = (13 * math.cos(angle) - 5 * math.cos(2 * angle)
         - 2 * math.cos(3 * angle) - math.cos(4 * angle))
    return x, -y  # minus, because y points down on a screen


def heartbeat(seconds):
    """Two bumps per beat: a big LUB, then a smaller dub."""
    phase = (seconds * BPM / 60) % 1
    lub = math.exp(-((phase - 0.15) / 0.07) ** 2)
    dub = math.exp(-((phase - 0.42) / 0.08) ** 2)
    return lub + 0.5 * dub


window = Tk()
window.title("heart")
window.resizable(False, False)
canvas = Canvas(window, width=WIDTH, height=HEIGHT, bg=BACKGROUND, highlightthickness=0)
canvas.pack()

# Slow sparkles drifting down behind the heart
sparkles = []
for _ in range(60):
    r = random.uniform(0.6, 1.8)
    color = blend(BACKGROUND, "#f3c9a5", random.uniform(0.2, 0.7))
    dot = canvas.create_oval(0, 0, 0, 0, fill=color, outline="")
    sparkles.append({"id": dot, "x": random.uniform(0, WIDTH), "y": random.uniform(0, HEIGHT),
                     "r": r, "speed": r * 11, "sway": random.uniform(0, 6.28)})

# The heart: most dots sit near the edge, some fade into the middle
dots = []
for _ in range(HEART_DOTS):
    x, y = heart_point(random.uniform(0, 2 * math.pi))
    depth = min(random.expovariate(5), 0.95)  # 0 = edge, 1 = middle
    scale = (1 - depth) * SIZE
    color = blend("#ff9dbb", "#8f1237", min(depth * 2.2, 1))
    dot = canvas.create_oval(0, 0, 0, 0, fill=color, outline="", state="hidden")
    dots.append({"id": dot,
                 "x": x * scale + random.gauss(0, 2.5), "y": y * scale + random.gauss(0, 2.5),
                 "from_x": random.uniform(-WIDTH, WIDTH), "from_y": random.uniform(-HEIGHT, HEIGHT),
                 "r": random.uniform(0.9, 2.3), "delay": random.uniform(0, 0.35),
                 "twinkle": random.uniform(0, 6.28)})

message = canvas.create_text(WIDTH / 2, 610, text="", fill="#f7d9d0", font=(FONT, 34))
small = canvas.create_text(WIDTH / 2, 665, text="", fill="#a8717f", font=("Courier", 12))
hint = canvas.create_text(WIDTH / 2, CENTER_Y, text="press space", fill="#a8717f", font=("Courier", 14))

start_time = None
last_frame = time.perf_counter()


def start(event=None):
    global start_time
    start_time = time.perf_counter()
    canvas.itemconfig(hint, state="hidden")
    for d in dots:
        canvas.itemconfig(d["id"], state="normal")


def draw():
    global last_frame
    now = time.perf_counter()
    passed = min(now - last_frame, 0.1)
    last_frame = now

    for s in sparkles:
        s["y"] += s["speed"] * passed
        if s["y"] > HEIGHT + 5:
            s["y"], s["x"] = -5, random.uniform(0, WIDTH)
        x, y, r = s["x"] + 8 * math.sin(now * 0.6 + s["sway"]), s["y"], s["r"]
        canvas.coords(s["id"], x - r, y - r, x + r, y + r)

    if start_time is not None:
        seconds = now - start_time
        progress = min(seconds / GATHER_SECONDS, 1)
        beat = heartbeat(seconds - GATHER_SECONDS) if progress == 1 else 0
        grow = 1 + 0.09 * beat

        for d in dots:
            t = min(max((progress - d["delay"]) / (1 - d["delay"]), 0), 1)
            t = 1 - (1 - t) ** 3  # fast at first, then settles gently
            x = CENTER_X + (d["from_x"] + (d["x"] - d["from_x"]) * t) * grow
            y = CENTER_Y + (d["from_y"] + (d["y"] - d["from_y"]) * t) * grow
            r = d["r"] * (1 + 0.3 * math.sin(now * 3 + d["twinkle"]) + 0.25 * beat)
            canvas.coords(d["id"], x - r, y - r, x + r, y + r)

        # Type the message one letter at a time once the heart has formed
        letters = max(int((seconds - GATHER_SECONDS - 1) * 9), 0)
        canvas.itemconfig(message, text=MESSAGE[:letters])
        canvas.itemconfig(small, text=SMALL_TEXT if letters > len(MESSAGE) + 8 else "")

    window.after(16, draw)


window.bind("<space>", start)
window.bind("<Escape>", lambda event: window.destroy())
window.focus_force()
draw()
window.mainloop()