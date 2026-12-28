#!/usr/bin/env python3
"""Writes the eight "AI in 2027" LinkedIn drafts and renders their 1200x1500 ASCII cards.

    python3 social/linkedin/forecast-2027.py
"""
import html
import math
import random
import subprocess
import tempfile
from pathlib import Path

HERE = Path(__file__).parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
W, H = 76, 32


def canvas():
    return [[" "] * W for _ in range(H)]


def put(c, x, y, s):
    for i, ch in enumerate(s):
        if ch != " " and 0 <= x + i < W and 0 <= y < H:
            c[y][x + i] = ch


def box(c, x, y, w, h, fill=" "):
    put(c, x, y, "+" + "-" * (w - 2) + "+")
    for j in range(1, h - 1):
        put(c, x, y + j, "|")
        put(c, x + 1, y + j, fill * (w - 2))
        put(c, x + w - 1, y + j, "|")
    put(c, x, y + h - 1, "+" + "-" * (w - 2) + "+")


def laptop():
    c = canvas()
    box(c, 12, 1, 52, 22)
    box(c, 14, 2, 48, 20)
    # a sun of model weights rising inside the screen
    for y in range(3, 21):
        for x in range(15, 61):
            d = math.hypot((x - 38) / 2, y - 13)
            if d < 7:
                put(c, x, y, "@%#*+=-"[int(d)])
            elif int(d) % 2 == 0 and d < 12:
                put(c, x, y, ".")
    put(c, 8, 23, "_" * 60)
    put(c, 6, 24, "/" + " =" * 31 + " \\")
    put(c, 4, 25, "/" + " =" * 33 + " \\")
    put(c, 2, 26, "/" + " " * 27 + "[__________]" + " " * 31 + "\\")
    put(c, 2, 27, "\\" + "_" * 70 + "/")
    put(c, 24, 30, "48 GB  .  no cloud  .  2027")
    return c


def horizon():
    c = canvas()
    # task length doubles every 3.6 months: the columns follow 2^(month / 3.6)
    for i, month in enumerate(range(13)):
        height = max(1, round(26 * 2 ** (month / 3.6) / 2 ** (12 / 3.6)))
        x = 4 + i * 5
        for y in range(28 - height, 28):
            put(c, x, y, "####" if month == 12 else "::::" if month % 2 else "====")
        put(c, x, 27 - height, ".--.")
        put(c, x + 1, 29, "DJFMAMJJASOND"[i])
    put(c, 2, 28, "-" * 70)
    put(c, 6, 3, "x10 in twelve months")
    put(c, 6, 4, "doubling every 3.6")
    return c


def funnel():
    c = canvas()
    random.seed(7)
    for y in range(0, 10):
        for x in range(2, 74, 3):
            if random.random() < 0.75:
                put(c, x + random.randrange(2), y, random.choice(["<>", "{}", "++", "PR", "//", "()"]))
    for j in range(10):
        put(c, 2 + j * 3, 11 + j, "\\")
        put(c, 73 - j * 3, 11 + j, "/")
        for x in range(4 + j * 3, 72 - j * 3, 2):
            if random.random() < 0.8 - j * 0.04:
                put(c, x, 11 + j, random.choice("#=+*"))
    for y in range(21, 25):
        put(c, 32, y, "|")
        put(c, 43, y, "|")
    put(c, 37, 22, "PR")
    box(c, 26, 25, 24, 5)
    put(c, 30, 27, "REVIEW  [ o_o ]")
    put(c, 36, 31, "v")
    return c


def vanishing_ide():
    c = canvas()
    box(c, 2, 1, 72, 30)
    put(c, 2, 3, "+" + "-" * 70 + "+")
    put(c, 4, 2, "o o o    main.ts  x   agent.ts  x")
    box_lines = [
        "  1  import { agent } from './agent'", "  2", "  3  export async function ship(task) {",
        "  4    const plan = await agent.plan(task)", "  5    for (const step of plan) {",
        "  6      await agent.edit(step)", "  7      await agent.test(step)", "  8    }",
        "  9    return agent.openPullRequest()", " 10  }", " 11", " 12  // you were here",
    ]
    random.seed(3)
    for j, line in enumerate(box_lines * 2):
        y = 5 + j
        if y > 28:
            break
        for i, ch in enumerate(line):
            # dissolve to dust from left to right
            fade = max(0.0, (i + j - 14) / 34)
            if ch != " ":
                put(c, 4 + i, y, ch if random.random() > fade else random.choice([".", "'", " ", " "]))
    for _ in range(170):
        put(c, random.randrange(44, 72), random.randrange(5, 29), random.choice(".,'`:"))
    return c


def watcher():
    c = canvas()
    cx, cy = 38, 14
    for y in range(3, 26):
        for x in range(4, 73):
            nx = (x - cx) / 34
            lid = 11 * (1 - nx * nx)
            dy = y - cy
            if abs(nx) <= 1 and abs(abs(dy) - lid) < 0.9:
                put(c, x, y, "#")
                continue
            d = math.hypot((x - cx) / 2, dy)
            if abs(dy) < lid - 1:
                if d < 2.5:
                    put(c, x, y, "@")
                elif d < 7:
                    put(c, x, y, "|/-\\"[int((math.atan2(dy, (x - cx) / 2) + math.pi) / math.pi * 8) % 4])
    put(c, 34, 12, "  ")
    put(c, 35, 12, "()")
    for x in (8, 24, 45, 61):
        put(c, x, 27, "[agent]")
        put(c, x + 3, 26, "^")
    put(c, 8, 29, "  |               |                    |               |")
    put(c, 10, 30, "+---------------+--------- log --------+---------------+")
    return c


def router():
    c = canvas()
    box(c, 2, 13, 16, 5)
    put(c, 6, 15, "your task")
    put(c, 18, 15, "-" * 10 + ">")
    box(c, 29, 12, 14, 7, ":")
    put(c, 31, 15, " ROUTER ")
    for y, name, price in ((2, "frontier", "$$$$"), (10, "flash", "$"), (18, "open wt.", "$$"), (26, "local", "0")):
        box(c, 56, y, 18, 5)
        put(c, 58, y + 1, name)
        put(c, 58, y + 3, price)
        ty = y + 2
        step = (ty - 15) / 10
        for i in range(12):
            yy = round(15 + step * min(i, 10))
            put(c, 43 + i, yy, "-" if abs(step) < 0.5 else ("\\" if step > 0 else "/"))
        put(c, 55, ty, ">")
    put(c, 4, 23, "$0.30 in / $1.20 out")
    put(c, 4, 24, "per million tokens")
    return c


def stars():
    c = canvas()
    cx, cy = 38, 15
    for k in range(12):
        a = 2 * math.pi * k / 12 - math.pi / 2
        x, y = round(cx + 24 * math.cos(a)), round(cy + 12 * math.sin(a))
        put(c, x - 1, y, "-*-")
        put(c, x, y - 1, "|")
        put(c, x, y + 1, "|")
    for y in range(9, 22):
        for x in range(26, 51):
            if math.hypot((x - cx) / 2, y - cy) < 6:
                put(c, x, y, ".")
    box(c, 30, 11, 17, 9)
    for y in range(12, 19):
        c[y][31:46] = " " * 15
    put(c, 33, 13, "ANNEX III")
    put(c, 33, 15, "02.12.27")
    put(c, 33, 17, "[x] [ ] [ ]")
    put(c, 30, 31, "high-risk: hiring, credit, school")
    return c


def ladder():
    c = canvas()
    for y in range(1, 31):
        put(c, 26, y, "||")
        put(c, 48, y, "||")
    for n, y in enumerate(range(3, 30, 4)):
        if y >= 22:  # the bottom rungs are gone
            put(c, 28, y, "-" if n % 2 else "- .")
            put(c, 45, y, ". -" if n % 2 else "-")
        else:
            put(c, 28, y, "=" * 20)
    put(c, 34, 0, " \\o/")
    put(c, 34, 1, "  |")
    put(c, 34, 2, " / \\")
    for y, label in ((7, "senior"), (15, "mid"), (27, "junior")):
        put(c, 54, y, "<-- " + label)
    put(c, 10, 28, "  o  ?")
    put(c, 10, 29, " /|\\")
    put(c, 10, 30, " / \\")
    put(c, 2, 31, "_" * 72)
    random.seed(11)
    for _ in range(18):
        put(c, random.randrange(29, 47), random.randrange(23, 31), random.choice(".,'-_"))
    return c


# (date, offset, slug, category, title, art, text)
POSTS = [
    ("2026-12-29", "+01:00", "forecast-laptop", "AI in 2027 · 1/8", "Last year's frontier runs on your laptop", laptop, """
Prediction for 2027: you will code offline, on a laptop, with what was a frontier model in 2026.

Epoch AI measured that open models small enough for a 48GB Mac reach the frontier about 11 months later. On that trend, Claude Fable 5 level lands on a MacBook around mid-2027. Factual recall still lags far behind.

https://ovaar.github.io/blog/ai-2027-laptop/

#ai #localllm #opensource
"""),
    ("2026-12-30", "+01:00", "forecast-horizon", "AI in 2027 · 2/8", "Agents take on ten times longer tasks", horizon, """
My bet for the end of 2027: agents finish tasks about ten times longer than they did a year earlier.

METR measures task length doubling roughly every 3.6 months. Twelve months of that is a factor of ten.

The catch: agents do worse on tasks that are costly to check. Your tests become the limit.

https://ovaar.github.io/blog/ai-2027-horizon/

#ai #aiagents #evals
"""),
    ("2026-12-31", "+01:00", "forecast-review", "AI in 2027 · 3/8", "Humans stop reading every diff", funnel, """
In 2027, serious teams will merge low-risk changes that no human has read.

A Harvard working paper on 718 firms found coding agents added about 30% more code, finished work did not measurably rise, and review took 49% longer.

I expect risk tiers, automated checks and human review where it matters.

https://ovaar.github.io/blog/ai-2027-review/

#codereview #aiagents #engineering
"""),
    ("2027-01-01", "+01:00", "forecast-ide", "AI in 2027 · 4/8", "The editor stops being the main window", vanishing_ide, """
Prediction: by the end of 2027, most of your day is not spent in an editor.

JetBrains, the company behind IntelliJ, wrote in December 2026 that the IDE as most people think of it is going away.

You will still open files. You will do it to check work, more than to write it.

https://ovaar.github.io/blog/ai-2027-ide/

#ide #developertools #ai
"""),
    ("2027-01-02", "+01:00", "forecast-watcher", "AI in 2027 · 5/8", "Every agent gets a watcher", watcher, """
My 2027 forecast: running an agent without a second system watching it will look careless.

The signs are there. OpenAI reported unexpected behaviour in teams of agents. Google DeepMind is testing a built-in security oversight agent. METR assessed how Anthropic monitors its own.

Plan for logs, limits and a way to stop it.

https://ovaar.github.io/blog/ai-2027-watcher/

#aisecurity #aiagents #monitoring
"""),
    ("2027-01-03", "+01:00", "forecast-router", "AI in 2027 · 6/8", "Nobody stays on one model", router, """
In 2027, picking one AI vendor will feel like picking one server for everything.

The price of a fixed level of performance fell about 13 times per year, Epoch AI found. Moonshot lists Kimi K3.2 Flash at $0.30 per million input tokens.

Route cheap work to cheap models and keep a second provider ready.

https://ovaar.github.io/blog/ai-2027-router/

#llm #inference #softwarearchitecture
"""),
    ("2027-01-04", "+01:00", "forecast-aiact", "AI in 2027 · 7/8", "Europe's AI deadline arrives", stars, """
One prediction with a date on it: autumn 2027 will be full of AI Act panic.

The rules for stand-alone high-risk systems apply from 2 December 2027. Think hiring, education and credit. AI built into regulated products follows in August 2028.

I expect many teams to discover late that their feature counts.

https://ovaar.github.io/blog/ai-2027-aiact/

#euaiact #compliance #ai
"""),
    ("2027-01-05", "+01:00", "forecast-junior", "AI in 2027 · 8/8", "The junior ladder loses its bottom rungs", ladder, """
The hardest 2027 forecast: junior hiring does not bounce back.

At Anthropic the junior share of new technical hires fell from 27% to 9%. Anthropic is an unusual company, but I do not expect it to stay alone.

Teams that still train juniors will have the seniors everyone wants later.

https://ovaar.github.io/blog/ai-2027-junior/

#hiring #softwareengineering #ai
"""),
]

PAGE = """<!doctype html><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=Newsreader:opsz,wght@6..72,400..600&display=swap" rel="stylesheet">
<style>
html,body{margin:0;background:#111110;color:#ededea;width:1200px;height:1500px;overflow:hidden}
body{padding:0 40px;box-sizing:border-box;display:flex;flex-direction:column;font-family:'Newsreader',Georgia,serif}
header{display:flex;justify-content:space-between;align-items:center;height:83px;border-bottom:1px solid #ededea;font:26px 'IBM Plex Mono',monospace}
header b{font-weight:400;letter-spacing:.4em}header span{font:20px 'Newsreader',serif;letter-spacing:.1em;opacity:.6}
.kicker{font:13px 'IBM Plex Mono',monospace;letter-spacing:.12em;text-transform:uppercase;margin:66px 0 16px}
h1{font-weight:400;font-size:82px;line-height:.98;letter-spacing:-.02em;margin:0 0 48px;max-width:960px}
.art{flex:1;margin-bottom:56px;background:#191918;border:1px solid #2a2a28;display:flex;align-items:center;justify-content:center}
pre{margin:0;font:500 23px/26px 'IBM Plex Mono',Menlo,monospace;font-variant-ligatures:none}
</style>
<header><b>OVAAR</b><span>ovaar.github.io</span><i style="width:160px"></i></header>
<div class="kicker">%s</div><h1>%s</h1><div class="art"><pre>%s</pre></div>
"""


BLOG = {f"forecast-{k}": d for k, d in [
    ("laptop", "2026-12-28"), ("horizon", "2026-12-29"), ("review", "2026-12-30"), ("ide", "2026-12-31"), ("watcher", "2027-01-01"), ("router", "2027-01-02"), ("aiact", "2027-01-03"), ("junior", "2027-01-04")]}


def main():
    for date, offset, slug, category, title, art, text in POSTS:
        name = f"{date}-{slug}"
        (HERE / f"{name}.md").write_text(
            f'+++\nlinkedin = "{date}T{"12:30" if date == "2027-01-05" else "08:30"}:00{offset}"\nblog = "{BLOG[slug]}T07:00:00+01:00"\nurl = "https://ovaar.github.io/blog/ai-2027-{slug[9:]}/"\nstatus = "scheduled"\nimage = "{name}.png"\n+++\n\n{text.strip()}\n'
        )
        drawing = "\n".join("".join(row) for row in art())
        with tempfile.TemporaryDirectory() as tmp:
            page = Path(tmp) / "card.html"
            page.write_text(PAGE % (category, title, html.escape(drawing)))
            subprocess.run(
                [CHROME, "--headless", "--hide-scrollbars", "--force-device-scale-factor=1",
                 "--window-size=1200,1500", "--virtual-time-budget=5000",
                 f"--user-data-dir={tmp}/profile", f"--screenshot={HERE / name}.png", page.as_uri()],
                check=True, capture_output=True, timeout=90,
            )
        body = [l for l in text.split() if not l.startswith(("#", "http"))]
        print(name, "words:", len(body))


if __name__ == "__main__":
    main()
