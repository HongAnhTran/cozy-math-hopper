# Cozy Math Hopper · Bước Nhảy Trí Tuệ

A cozy mental-math game for primary-school children. Solve a question, hop to the right stone, raise a dragon and decorate its nest. Plays in any modern browser, in Vietnamese and English.

**[Play it now](https://honganhtran.github.io/cozy-math-hopper/)** · [Design document (Vietnamese)](docs/GDD.md)

![The game on desktop](docs/images/desktop.png)

| Hop | Nest | For parents |
| :---: | :---: | :---: |
| ![A run in progress](docs/images/play.png) | ![The decorated nest](docs/images/nest.png) | ![Progress report for parents](docs/images/parents.png) |

## What is in the game

- Four areas, from addition up to 20 to two-step expressions, and three speeds plus an untimed mode
- Mistakes are safe: the game shows the right answer, and the question comes back later for review
- A pet that grows with every berry, evolves through four forms and reacts to how you play
- Twelve outfits to earn and wear, and a nest where the pet uses the furniture you buy
- A daily goal and a day streak with rest days
- A report for parents: accuracy by operation and by times table
- Touch, mouse, or three arrow keys printed on the stones plus Enter to start, night colors, reduced-motion support

## Technical notes

- **One HTML file, no framework, no build step.** Plain JavaScript, CSS and inline SVG. The only outside request is the Lexend web font.
- **All art is code.** The four pet forms share one body and add parts per level. Sound effects are synthesized with the Web Audio API.
- **Answer choices that resist guessing.** In the first design, the middle number was right about 56% of the time. The generator now picks the rank of the right answer evenly and builds wrong choices from real mistakes, such as a forgotten carry or the wrong order of operations.
- **Economy balanced by simulation.** [`tools/balance_sim.py`](tools/balance_sim.py) showed that a fluent player could finish all content in about 5 runs. After rebalancing it takes about 17. Player speed and accuracy in the simulation are assumptions, not measured data.
- **Saves are versioned and validated**, with import and export by code. Nothing leaves the device.

## Changed after player feedback

- **"Using the touchpad on a laptop is slow."** Keys already worked, but nothing on screen said so. The controls are now three arrow keys, printed on the stones, and Enter to start, so children have little to remember.
- **"Rewards are not exciting, the character does not interact with them."** The pet now grows, wears outfits during runs, and walks over to sleep, swim or read with the furniture.

## Run it

Open `index.html` in a browser. Add `?debug` to the address when it is served over HTTP to show the testing tools.

```sh
node --test tests/*.test.js     # checks 400,000 generated questions
python3 tools/balance_sim.py    # reruns the balance simulation
```

## Credits

Game concept and original design document by [Hong Anh Tran](https://github.com/HongAnhTran). The code, artwork and rebalancing were made with Claude, an AI assistant by Anthropic, under their direction.

## License

© 2026 Hong Anh Tran. All rights reserved. You are welcome to play the game and read the code; please ask before reusing it.
