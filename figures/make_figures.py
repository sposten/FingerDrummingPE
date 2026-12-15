#!/usr/bin/env python3
"""Figures for The "Pro Enough" Guide to Finger Drumming.

Hand-written SVG, no dependencies:  python3 figures/make_figures.py
Colour rule for this guide: never colour alone. Blue/orange/purple/grey plus
shapes, patterns and text labels, so red/green colour-blind readers lose nothing.
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent
INK, GREY, LIGHT = "#0f172a", "#64748b", "#e2e8f0"
BLUE, ORANGE, PURPLE = "#2563eb", "#ea580c", "#7c3aed"
FONT = "font-family='Helvetica, Arial, sans-serif'"

# pad index 0 = bottom-left, same as the Finger Drumming Trainer
PAD_NAMES = ["Kick", "Snare", "Closed Hat", "Open Hat",
             "Kick 2", "Side Stick", "Pedal Hat", "Ride",
             "Floor Tom", "Mid Tom", "High Tom", "Crash",
             "FX 1", "FX 2", "FX 3", "FX 4"]
L_KEYS = "ZXCVASDFQWER1234"
R_KEYS = ["M", ",", ".", "/", "J", "K", "L", ";", "U", "I", "O", "P", "7", "8", "9", "0"]


def svg(w, h, body):
    return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {w} {h}' width='{w}' height='{h}' {FONT}>"
            f"<rect width='{w}' height='{h}' fill='white'/>{body}</svg>\n")


def text(x, y, s, size=13, fill=INK, anchor="middle", weight="normal"):
    s = s.replace("&", "&amp;").replace("<", "&lt;")
    return f"<text x='{x}' y='{y}' font-size='{size}' fill='{fill}' text-anchor='{anchor}' font-weight='{weight}'>{s}</text>"


def pad_xy(i, x0, y0, size, gap):
    row, col = divmod(i, 4)
    return x0 + col * (size + gap), y0 + (3 - row) * (size + gap)


def fig_grid_map():
    """The 16-pad grid with sound, both key labels and a row role."""
    size, gap, x0, y0 = 120, 12, 40, 50
    roles = ["Row 1: the core (kick, snare, hats)", "Row 2: second kick, side stick, pedal hat, ride",
             "Row 3: toms and crash", "Row 4: FX, bass and melodic pads"]
    b = [text(300, 30, "The 16-pad grid (pad 1 is bottom-left)", 16, weight="bold")]
    for i in range(16):
        x, y = pad_xy(i, x0, y0, size, gap)
        row = i // 4
        dash = "" if row % 2 == 0 else " stroke-dasharray='6 4'"
        fill = ["#dbeafe", "#ffedd5", "#ede9fe", "#f1f5f9"][row]
        b.append(f"<rect x='{x}' y='{y}' width='{size}' height='{size}' rx='12' fill='{fill}' stroke='{INK}' stroke-width='2'{dash}/>")
        b.append(text(x + 12, y + 20, f"{i + 1}", 12, GREY, "start"))
        b.append(text(x + size / 2, y + 52, PAD_NAMES[i], 15, weight="bold"))
        b.append(text(x + size / 2, y + 82, f"left key {L_KEYS[i]}", 12))
        b.append(text(x + size / 2, y + 100, f"right key {R_KEYS[i]}", 12))
    for r in range(4):
        y = y0 + (3 - r) * (size + gap) + size / 2 + 5
        b.append(text(x0 + 4 * (size + gap) + 6, y, roles[r], 13, anchor="start"))
    return svg(900, y0 + 4 * (size + gap) + 20, "".join(b))


def fig_timing_windows():
    """Perfect / great / good windows around a target note, plus the extra-hit zone."""
    W, cx, y = 860, 430, 120
    px_ms = 2.6
    b = [text(W / 2, 30, "How the trainer judges one hit (target note at 0 ms)", 16, weight="bold")]
    bands = [(120, "#f1f5f9", "Good (50 pts)", "none"), (70, "#ffedd5", "Great (80 pts)", "6 3"),
             (35, "#dbeafe", "Perfect (100 pts)", "none")]
    for ms, fill, label, dash in bands:
        w = ms * px_ms
        b.append(f"<rect x='{cx - w}' y='{y - 40}' width='{2 * w}' height='80' fill='{fill}' stroke='{INK}' stroke-dasharray='{dash}'/>")
    for side in (-1, 1):
        x = cx + side * 120 * px_ms
        x2 = cx + side * 160 * px_ms
        b.append(f"<line x1='{x}' y1='{y}' x2='{x2}' y2='{y}' stroke='{PURPLE}' stroke-width='3' stroke-dasharray='2 5'/>")
        b.append(text((x + x2) / 2, y - 50, "Extra hit", 12, PURPLE, weight="bold"))
        b.append(text((x + x2) / 2, y - 36, "(nothing to match)", 11, PURPLE))
    b.append(f"<line x1='{cx}' y1='{y - 55}' x2='{cx}' y2='{y + 55}' stroke='{INK}' stroke-width='3'/>")
    b.append(f"<polygon points='{cx - 8},{y - 62} {cx + 8},{y - 62} {cx},{y - 50}' fill='{INK}'/>")
    for ms in (-120, -70, -35, 0, 35, 70, 120):
        x = cx + ms * px_ms
        b.append(f"<line x1='{x}' y1='{y + 40}' x2='{x}' y2='{y + 50}' stroke='{INK}'/>")
        b.append(text(x, y + 66, f"{ms:+d} ms" if ms else "0", 12))
    b.append(text(cx + 8, y + 5, "Perfect", 14, BLUE, "start", weight="bold"))
    b.append(text(cx - 52 * px_ms, y + 5, "Great", 13, ORANGE, weight="bold"))
    b.append(text(cx + 52 * px_ms, y + 5, "Great", 13, ORANGE, weight="bold"))
    b.append(text(cx - 95 * px_ms, y + 5, "Good", 13, GREY, weight="bold"))
    b.append(text(cx + 95 * px_ms, y + 5, "Good", 13, GREY, weight="bold"))
    b.append(text(cx - 140 * px_ms, y + 100, "EARLY (rushing)", 13, anchor="middle", weight="bold"))
    b.append(text(cx + 140 * px_ms, y + 100, "LATE (dragging)", 13, anchor="middle", weight="bold"))
    b.append(text(W / 2, y + 100, "A note with no hit inside ±120 ms is a Miss (0 pts)", 12, GREY))
    return svg(W, 240, "".join(b))


def fig_fingers_rock():
    """Finger assignment for a basic rock beat on the bottom row, plus a 'parked' finger."""
    size, gap, x0, y0 = 110, 14, 40, 60
    b = [text(330, 30, "Who plays what: the first rock beat (Trainer lesson 7)", 16, weight="bold")]
    roles = {0: ("Kick", "L middle", "playing"), 1: ("Snare", "L index", "playing"),
             2: ("Closed Hat", "R index", "playing"), 3: ("Open Hat", "R middle", "parked"),
             4: ("Kick 2", "", "idle"), 5: ("Side Stick", "", "idle"),
             6: ("Pedal Hat", "", "idle"), 7: ("Ride", "", "idle")}
    for i in range(8):
        row, col = divmod(i, 4)
        x, y = x0 + col * (size + gap), y0 + (1 - row) * (size + gap)
        name, finger, state = roles[i]
        if state == "playing":
            style = f"fill='#dbeafe' stroke='{BLUE}' stroke-width='4'"
        elif state == "parked":
            style = f"fill='#ffedd5' stroke='{ORANGE}' stroke-width='3' stroke-dasharray='8 5'"
        else:
            style = f"fill='#f8fafc' stroke='{LIGHT}' stroke-width='2'"
        b.append(f"<rect x='{x}' y='{y}' width='{size}' height='{size}' rx='12' {style}/>")
        b.append(text(x + size / 2, y + 40, name, 14, INK if state != "idle" else GREY, weight="bold"))
        if finger:
            b.append(text(x + size / 2, y + 66, finger, 13))
            b.append(text(x + size / 2, y + 88, "PLAYS" if state == "playing" else "hovers, silent", 11,
                          BLUE if state == "playing" else ORANGE, weight="bold"))
    lx = x0 + 4 * (size + gap) + 10
    b.append(f"<rect x='{lx}' y='70' width='26' height='26' rx='5' fill='#dbeafe' stroke='{BLUE}' stroke-width='4'/>")
    b.append(text(lx + 36, 89, "solid border: finger plays this pad", 13, anchor="start"))
    b.append(f"<rect x='{lx}' y='112' width='26' height='26' rx='5' fill='#ffedd5' stroke='{ORANGE}' stroke-width='3' stroke-dasharray='6 4'/>")
    b.append(text(lx + 36, 131, "dashed border: finger parks here,", 13, anchor="start"))
    b.append(text(lx + 36, 148, "ready, but must NOT strike", 13, anchor="start"))
    b.append(text(lx, 190, "Pattern (8 steps = 1 bar of eighths):", 13, anchor="start", weight="bold"))
    rows = [("Hat  ", "x x x x x x x x"), ("Snare", ". . x . . . x ."), ("Kick ", "x . . . x . . .")]
    for k, (n, p) in enumerate(rows):
        b.append(f"<text x='{lx}' y='{214 + k * 20}' font-family='Menlo, Consolas, monospace' font-size='14' fill='{INK}'>{n}  {p}</text>")
    b.append(f"<text x='{lx}' y='{214 + 3 * 20}' font-family='Menlo, Consolas, monospace' font-size='14' fill='{GREY}'>count  1 + 2 + 3 + 4 +</text>")
    return svg(940, y0 + 2 * (size + gap) + 10, "".join(b))


def fig_tempo_ladder():
    """Auto speed-up: a 5-point ladder from 80% to 100%, only on clean loops."""
    W, H, x0, y0, plot_w, plot_h = 860, 300, 70, 40, 740, 200
    loops = [  # (accuracy of the loop, tempo percent while playing it)
        (84, 80), (91, 80), (93, 85), (88, 90), (92, 90), (95, 95), (87, 100), (90, 100), (94, 100)]
    tempo = 80
    pts, b = [], [text(W / 2, 24, "Auto speed-up: the tempo only climbs after a loop at 90% or better", 15, weight="bold")]
    for v in (70, 80, 90, 100, 110):
        y = y0 + plot_h - (v - 70) / 40 * plot_h
        b.append(f"<line x1='{x0}' y1='{y}' x2='{x0 + plot_w}' y2='{y}' stroke='{LIGHT}'/>")
        b.append(text(x0 - 10, y + 4, f"{v}%", 12, GREY, "end"))
    b.append(text(20, y0 + plot_h / 2, "tempo", 12, GREY, "middle"))
    step = plot_w / len(loops)
    tempo = 80
    for k, (acc, _) in enumerate(loops):
        x = x0 + step * (k + 0.5)
        y = y0 + plot_h - (tempo - 70) / 40 * plot_h
        pts.append((x, y))
        clean = acc >= 90
        if clean:
            b.append(f"<circle cx='{x}' cy='{y}' r='9' fill='{BLUE}'/>")
        else:
            b.append(f"<rect x='{x - 8}' y='{y - 8}' width='16' height='16' fill='white' stroke='{ORANGE}' stroke-width='3'/>")
        b.append(text(x, y0 + plot_h + 22, f"loop {k + 1}", 11, GREY))
        b.append(text(x, y0 + plot_h + 38, f"{acc}%", 12, BLUE if clean else ORANGE, weight="bold"))
        if clean and tempo < 100:
            tempo = min(100, tempo + 5)
    path = " ".join(f"{x},{y}" for x, y in pts)
    b.insert(1, f"<polyline points='{path}' fill='none' stroke='{INK}' stroke-width='2' stroke-dasharray='4 4'/>")
    b.append(f"<circle cx='{x0 + 10}' cy='{H - 8}' r='6' fill='{BLUE}'/>")
    b.append(text(x0 + 22, H - 4, "clean loop (90%+): next loop is 5 points faster", 12, anchor="start"))
    b.append(f"<rect x='{x0 + 380}' y='{H - 14}' width='12' height='12' fill='white' stroke='{ORANGE}' stroke-width='3'/>")
    b.append(text(x0 + 400, H - 4, "messy loop: tempo holds, try again", 12, anchor="start"))
    return svg(W, H + 6, "".join(b))


def fig_count_grid():
    """One bar, three ways to slice it: quarters, eighths, sixteenths, with the spoken count."""
    W, x0, cell = 860, 150, 42
    b = [text(W / 2, 26, "One bar of 4/4, sliced three ways", 16, weight="bold")]
    rows = [("Quarters (div 1)", 4, ["1", "2", "3", "4"]),
            ("Eighths (div 2)", 8, ["1", "+", "2", "+", "3", "+", "4", "+"]),
            ("Sixteenths (div 4)", 16, ["1", "e", "+", "a", "2", "e", "+", "a", "3", "e", "+", "a", "4", "e", "+", "a"])]
    total = 16 * cell
    for r, (label, n, words) in enumerate(rows):
        y = 50 + r * 62
        b.append(text(x0 - 12, y + 26, label, 13, anchor="end", weight="bold"))
        w = total / n
        for k in range(n):
            on_beat = (k * 4 // n) * n == k * 4 if n >= 4 else True
            is_beat = (k % (n // 4) == 0)
            fill = "#dbeafe" if is_beat else "white"
            b.append(f"<rect x='{x0 + k * w}' y='{y}' width='{w}' height='40' fill='{fill}' stroke='{INK}'/>")
            b.append(text(x0 + k * w + w / 2, y + 26, words[k], 15 if is_beat else 13, INK if is_beat else GREY,
                          weight="bold" if is_beat else "normal"))
    b.append(f"<rect x='{x0}' y='{50 + 3 * 62 - 4}' width='16' height='16' fill='#dbeafe' stroke='{INK}'/>")
    b.append(text(x0 + 24, 50 + 3 * 62 + 9, "shaded, bold = on the beat (your foot taps here)", 12, anchor="start"))
    return svg(W, 50 + 3 * 62 + 24, "".join(b))


def fig_two_finger_roll():
    """Single-finger repeats vs two-finger alternation: travel per hit."""
    W, H = 860, 250
    b = [text(W / 2, 26, "Why two fingers beat one: each finger does half the work", 16, weight="bold")]
    def lane(y, label, seq, colors):
        out = [text(150, y + 6, label, 13, anchor="end", weight="bold")]
        for k, f in enumerate(seq):
            x = 180 + k * 40
            if f == "I":
                out.append(f"<circle cx='{x}' cy='{y}' r='13' fill='{BLUE}'/>")
                out.append(text(x, y + 5, "I", 12, "white", weight="bold"))
            else:
                out.append(f"<rect x='{x - 12}' y='{y - 12}' width='24' height='24' fill='white' stroke='{ORANGE}' stroke-width='3'/>")
                out.append(text(x, y + 5, "M", 12, ORANGE, weight="bold"))
        return out
    seq1 = ["I"] * 16
    seq2 = ["I", "M"] * 8
    b += lane(80, "one finger", seq1, None)
    b += lane(150, "index + middle", seq2, None)
    b.append(text(180, 112, "16 hits, one finger: it must lift and fall 16 times per bar", 12, GREY, "start"))
    b.append(text(180, 182, "16 hits, two fingers: each lifts and falls 8 times, with a rest between", 12, GREY, "start"))
    b.append(f"<circle cx='190' cy='222' r='9' fill='{BLUE}'/>")
    b.append(text(206, 227, "I = index finger", 12, anchor="start"))
    b.append(f"<rect x='340' y='213' width='18' height='18' fill='white' stroke='{ORANGE}' stroke-width='3'/>")
    b.append(text(366, 227, "M = middle finger", 12, anchor="start"))
    return svg(W, H, "".join(b))


def main():
    figs = {
        "fig01_grid_map.svg": fig_grid_map(),
        "fig02_count_grid.svg": fig_count_grid(),
        "fig03_timing_windows.svg": fig_timing_windows(),
        "fig04_fingers_rock.svg": fig_fingers_rock(),
        "fig05_tempo_ladder.svg": fig_tempo_ladder(),
        "fig06_two_finger_roll.svg": fig_two_finger_roll(),
    }
    for name, s in figs.items():
        (OUT / name).write_text(s)
        print("wrote", name)


if __name__ == "__main__":
    main()
