"""Monte Carlo simulation of the game economy.

Reads the current prices and timers from index.html, then plays many careers in the
Relaxed speed, always in the highest unlocked area, buying the cheapest thing first.
Answer times and accuracy below are assumptions, not measured player data.

Run: python3 tools/balance_sim.py
"""
import random
import re
import statistics
from pathlib import Path

random.seed(5)
SRC = (Path(__file__).resolve().parent.parent / "index.html").read_text(encoding="utf-8")


def block(start, end):
    i = SRC.index(start)
    return SRC[i:SRC.index(end, i)]


def numbers(text):
    return [float(x) for x in text.split(",")]


HOME = [list(zip(numbers(w), numbers(g))) for w, g in re.findall(r"w: \[([\d, ]+)\], g: \[([\d, ]+)\]", block("const HOME = {", "const foot"))]
GEAR = sorted((int(w), int(g or 0)) for w, g in re.findall(r"s: '\w+',.*?w: (\d+),(?: g: (\d+),)?", block("const GEAR = {", "const SETS")))
XP = numbers(re.search(r"XP = \[([\d, ]+)\]", SRC)[1])
RUN = float(re.search(r"const RUN = (\d+)", SRC)[1])
ZONES = [tuple(map(float, z)) for z in re.findall(r"b: (\d), w: (\d), g: (\d), k: ([\d.]+)", SRC)]
STONE = float(re.search(r"t: (\d+), m: 1,", SRC)[1])
assert len(HOME) > 4 and len(ZONES) == 4 and GEAR

PLAYERS = {  # seconds per question and accuracy, per area
    "slow child": ([6, 10, 7, 12], [.93, .88, .90, .85]),
    "average child": ([3, 4.8, 3.6, 6], [.93, .88, .90, .85]),
    "fluent player": ([1.3, 2.3, 1.6, 3.2], [.98, .95, .96, .94]),
}


def play(times, acc, z, level):
    """One 75-second run. Returns finished, berries, wood, crystals."""
    berry, wood, gem, k = ZONES[z]
    clock, combo, charge, shield, lily = RUN, 0, 0, False, 2
    b = w = g = 0
    double = 2 if level == 4 else 1
    while True:
        t, limit = times[z] * random.lognormvariate(-.06, .35), STONE * k
        if min(t, limit) >= clock:
            return True, b + 2 + berry, w + (8 + 4 * wood) * double, g + (z > 1)
        clock -= min(t, limit)
        if t <= limit and random.random() < acc[z]:
            combo += 1
            b += berry
            if combo >= 3:
                w += wood * double
                g += gem if combo % 3 == 0 else 0
            if level > 1 and not shield:
                charge += 1
                if charge == 5:
                    shield, charge = True, 0
        elif shield:
            shield = False
        elif lily:
            lily -= 1
            combo = charge = 0
        else:
            return False, b, w, g


def career(times, acc):
    xp = wood = gems = runs = 0
    home, gear, first, dragon = [0] * len(HOME), list(GEAR), None, None
    while any(n < len(p) for n, p in zip(home, HOME)) or gear:
        runs += 1
        level = sum(xp >= x for x in XP)
        _, b, w, g = play(times, acc, level - 1, level)
        xp, wood, gems = xp + b, wood + w, gems + g
        if dragon is None and xp >= XP[3]:
            dragon = runs
        while True:
            shop = [(*HOME[i][home[i]], i) for i in range(len(HOME)) if home[i] < len(HOME[i])] + [(*x, -1) for x in gear[:1]]
            shop = sorted(x for x in shop if x[0] <= wood and x[1] <= gems)
            if not shop:
                break
            price, cost, i = shop[0]
            wood, gems, first = wood - price, gems - cost, first or (runs if price else None)
            if i < 0:
                gear.pop(0)
            else:
                home[i] += 1
    return first, dragon, runs


if __name__ == "__main__":
    print(f"furniture {sum(p for h in HOME for p, _ in h):.0f} wood, outfits {sum(p for p, _ in GEAR)} wood ({len(GEAR)} pieces)")
    for name, (times, acc) in PLAYERS.items():
        finish = [statistics.mean(play(times, acc, z, z + 1)[0] for _ in range(4000)) for z in range(4)]
        first, dragon, everything = (statistics.median(x) for x in zip(*(career(times, acc) for _ in range(200))))
        print(f"{name}: reaches the shore {', '.join(f'{x:.0%}' for x in finish)} (areas 1-4); "
              f"first purchase after {first:.0f} runs, final dragon {dragon:.0f}, everything {everything:.0f}")
