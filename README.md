# FingerDrummingPE — The "Pro Enough" Guide to Finger Drumming

A friendly, practical beginner's guide to finger drumming on pads, a computer keyboard or a touch screen, with a focus most tutorials skip: **training your brain to stop bad hits**, and building real coordination across multiple fingers and both hands.

## Files in This Repository

- **[`pro-enough-finger-drumming-guide.md`](pro-enough-finger-drumming-guide.md)** — Full Markdown source (36 sections, 6 SVG figures, 5 Mermaid diagrams, drills and Try It Yourself exercises).
- **[`pro-enough-finger-drumming-guide.html`](pro-enough-finger-drumming-guide.html)** — Standalone, offline HTML (figures and diagrams inlined).
- **[`pro-enough-finger-drumming-guide.pdf`](pro-enough-finger-drumming-guide.pdf)** — Letter-size PDF.
- **[`figures/`](figures/)** — the SVG figures plus [`make_figures.py`](figures/make_figures.py) to regenerate them (no dependencies).
- **[`REVIEW_NOTES_FOR_LLMS.md`](REVIEW_NOTES_FOR_LLMS.md)** — notes for AI (and human) reviewers: which claims to check, where the app facts come from, and how to send fixes.

## The Tools It Uses

The guide works with any pad controller or app, and points to two free browser tools wherever an exercise maps onto them:

- **[Finger Drumming Trainer](https://proenough.com/tools/drumtrainer/)** — thirty lessons from two pads to sixteen, scored to the millisecond, with Watch, Wait mode, Practice (with Auto speed-up) and tests. It counts **extra hits** separately, which the guide uses as a coaching signal.
- **[Finger Drums](https://proenough.com/tools/fingerdrums/)** — a 16-pad drum machine with eighteen kits, demo grooves, a loop recorder, keys mode and expert tools.

## What's Inside

1. **Part 1: Getting Started** — what finger drumming is and a 90-second history (LM-1, TR-808, MPC60, Maschine, Push), the gear that matters (velocity, key rollover, Bluetooth latency), setting up both tools and calibrating latency, posture and the strike-and-lift, and the counting you need.
2. **Part 2: Why Your Fingers Misfire** — seven named kinds of bad hit, how the trainer scores them, the "race" between going and stopping, finger enslaving and mirror movements, rushing and the urge to fill silence, attention and chunking, and how practice, sleep and mixing build skill.
3. **Part 3: Training the Brakes** — slow-enough-to-be-clean and the Auto speed-up ladder, rests as notes, hover-and-park for idle fingers, go/no-go drills, using the extra counter as a coach, freeze drills, killing flams and doubles, and building a map of the grid in your head.
4. **Part 4: Multiple Fingers and Two Hands** — finger assignment (the drummer's split), single strokes and two-finger alternation, independence by layering, rolls, dynamics and ghost notes, fills and moving around the grid, and linear drumming.
5. **Part 5: Running Scenario — Six Weeks from Two Pads to the Hero Routine** — one week per trainer chapter, a daily session template, a Finger Drums session each week, and a sample learner's log with real-looking problems and fixes.
6. **Part 6: Beyond the Course** — designing your own practice and breaking plateaus, turning practice into tracks (quantizing honestly, layered vs live, performing), hand health, and a **"Something broke, now what?"** troubleshooting playbook.
7. **Appendix A:** Cheat sheet (grid and keys, finger assignments, trainer numbers, counting, bad hit → first drill).
8. **Appendix B:** A–Z glossary.
9. **Appendix C:** Where to learn more.

## Build

```bash
python3 figures/make_figures.py
~/Claude/pe-guides-kit/.venv/bin/python ~/Claude/pe-guides-kit/build_guide.py ~/Claude/FingerDrummingPE/pro-enough-finger-drumming-guide.md
```

## Read It Online

The latest edition of this guide, and the rest of the series, is free at **[proenough.com/guides](https://proenough.com/guides/)**.

## Suggest a Change

Corrections and improvements are welcome. [Open an issue](../../issues/new/choose) to flag a mistake, or send a pull request that edits `pro-enough-finger-drumming-guide.md` (the HTML and PDF are rebuilt after merging). See [`CONTRIBUTING.md`](CONTRIBUTING.md), and if you're an AI reviewer, [`REVIEW_NOTES_FOR_LLMS.md`](REVIEW_NOTES_FOR_LLMS.md).

## License

© 2026 Sam Posten, ProEnough LLC. Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (see [`LICENSE`](LICENSE)). You're free to read, print, share, and adapt it, including for classes and workshops, as long as you credit "Sam Posten, ProEnough LLC (proenough.com)" and share adapted versions under the same license.
