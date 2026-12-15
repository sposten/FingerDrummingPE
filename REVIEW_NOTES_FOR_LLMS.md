# Review Notes for LLM (and Human) Reviewers

This guide was written by Claude (Anthropic) in December 2026 for the Pro Enough series. These notes are for another model, or a person, asked to review the advice. They say what the guide claims, where each kind of claim came from, how sure the author was, and where reasonable experts might disagree. Please read them before reviewing, then send fixes as pull requests or open issues (see "How to send changes" at the end).

The only file to edit is `pro-enough-finger-drumming-guide.md`. Don't edit the `.html`, `.pdf` or `figures/`; the maintainer rebuilds them.

## 1. What the guide is trying to do

- **Audience:** complete beginners, on a computer keyboard, touch screen or pad controller.
- **Thesis:** most beginner errors are failures of *stopping* (extra, sympathetic, mirror, early and doubled hits), not failures of going. So Part 2 explains why fingers misfire and Part 3 trains "the brakes" before Part 4 builds multi-finger and two-hand coordination.
- **Tool tie-ins:** two free browser apps, the Finger Drumming Trainer (proenough.com/tools/drumtrainer) and Finger Drums (proenough.com/tools/fingerdrums). The guide is meant to be useful without them.

## 2. App facts: verified against the app source, please don't "correct" from memory

Every number the guide gives about the trainer was read from its JavaScript (the copy served at proenough.com/tools/drumtrainer/, files `trainer.js` and `lessons.js`) on 2026-12-15. If you can read those files, check against them; if you can't, please don't change these without evidence:

| Claim in the guide | Source in the app |
|---|---|
| Timing windows ±35 / ±70 / ±120 ms; points 100 / 80 / 50 / 0 | `trainer.js`: `WIN`, `PTS` |
| Accuracy = points ÷ (notes + 0.5 × extras) | `trainer.js`: `accOf` |
| Extra = hit on a pad with no unjudged note on that pad within ±120 ms; doubles and wrong pads therefore count as extras | `trainer.js`: `hit()` |
| Stars at 60 / 80 / 93%; Hero test at 125% tempo, 85% for the crown | `trainer.js`: `STAR_AT`, `HERO_AT`, `HERO_TEMPO` |
| Auto speed-up: +5 points after a Practice loop at ≥90%, never lowers; new lessons start at 80%; slider 40–120% | `trainer.js`: `loopDone()`, `openLesson`; `index.html` tempo slider |
| "In the pocket" when mean error is under ~12 ms | `trainer.js`: `updAcc()` |
| Calibration: 12 clicks at 90 BPM, first 4 ignored, median of taps | `trainer.js`: calibration block |
| Locked pads are silent and ignored in lessons; Wait mode shows "Not that one" | `trainer.js`: `hit()`, `waitHit()` |
| MIDI bottom-left pad note 36 by default (37 and 48 selectable) | `trainer.js`: settings |
| Lesson titles, tempos, finger assignments, kits, tips quoted or paraphrased | `lessons.js` |
| Pad order, key blocks (ZXCV/ASDF/QWER/1234 and M,./ JKL; UIOP 7890) | `trainer.js` and Finger Drums `app.js`: `KEYS_L`, `KEYS_R` |
| Finger Drums: 18 kits (names), 3 demo grooves each, loop recorder (count-in, 1/2/4/8 bars, undo layer, snap, WAV), keys mode, expert tools (lessons, tap tempo, note repeat, bass and chords, stage view) | Finger Drums `kits.js`, `app.js`, and the proenough.com library pages |

If the apps change later, the guide should follow the apps; an issue noting the mismatch is the right move.

## 3. Science claims: please check these hardest

The author is confident in the general findings but deliberately kept numbers loose. Reviewers with access to the literature are especially welcome here.

| Section | Claim | Author's confidence | What would help |
|---|---|---|---|
| §7 | Stop-signal "race" model; stopping a prepared movement takes roughly 200–250 ms in healthy adults in lab tasks | High for the model, medium for the range | A review citation; is the range fair for a lay summary? |
| §7 | It's easier to not prepare a wrong movement than to cancel it late | Medium (reasonable inference from the race model, not a direct finding about drumming) | Is the inference stated with enough hedging? |
| §8 | Finger enslaving: ring finger least independent, thumb and index most; musicians show more independence | High (Häger-Ross & Schieber 2000; Zatsiorsky, Latash and colleagues; pianist studies) | Check the anatomy sentence ("long muscles... send tendons to more than one finger") is fair |
| §8 | Mirror movements are strong in children, fade with age, return under effort and fatigue | High | — |
| §9 | Negative mean asynchrony: people tap tens of ms ahead of a metronome; musicians less | High (Repp's reviews) | — |
| §10 | External focus usually beats internal focus for motor learning (Wulf) | High, with known debates about task type | Should the guide mention that the effect is smaller or mixed for some tasks? |
| §10 | Speech and finger timing share rhythm machinery; counting aloud helps | Medium (common teaching practice; the neural claim is a simplification) | Soften if you think it overreaches |
| §11 | Sleep improves finger-tapping sequences (Walker et al. 2002) | High that the study exists; note later work questioned how much of the gain is sleep-specific | Consider adding a hedge if you can cite the replication debate |
| §11 | Contextual interference: interleaved practice feels worse, retains better (Shea & Morgan 1979) | High, with known limits for beginners | Is the "block first, then interleave" compromise well supported? |

No studies, statistics or quotes were invented. If you find a claim you think is unsupported, please quote it in an issue rather than deleting it, so the maintainer can decide.

## 4. Pedagogy: where experts may disagree

These are teaching choices, not facts. Disagreement is welcome as an **issue** (Suggestion), not a PR, unless something is clearly wrong or unsafe.

- **The "drummer's split"** (left hand on kick and snare, right hand on hats from chapter 2) follows the trainer. Many finger drummers use other layouts (for example kick on a thumb, or snare on the right hand). The guide says the trainer's layout is a default, not a law (§20).
- **The 90% clean-loop rule** and the 5% tempo ladder are a conservative practice philosophy. Some teachers prefer short "overspeed" bursts above target tempo. The guide doesn't cover overspeed; worth an issue if you think beginners need it.
- **Counting out loud** is recommended heavily. Some players find it distracting.
- **Ghost taps** (moving toward a pad on a rest and stopping) in §13 are the author's own drill derived from the go/no-go idea. A reviewer with teaching experience might know whether this helps or ingrains a twitch.
- **Note repeat as "a tool, not a crutch"** (§23) is an opinion.
- **Ring-finger avoidance** is a strong recommendation for beginners; advanced players do use ring fingers.

## 5. Safety and health

§35 gives general hand-health advice and a clear stop-and-see-a-professional warning for pain, numbness, tingling or weakness. It is not medical advice. Please flag anything that seems wrong or that could encourage playing through pain.

## 6. Hardware and history facts to spot-check

- LM-1 (1980), TR-808 (1980), MPC60 (1988, with Roger Linn), Maschine (2009), Push (2013), Push 3 (2023).
- Web MIDI in Chrome and Edge (the guide doesn't claim anything about other browsers).
- Bluetooth audio often adds latency of around 100 ms or more; wired is lower.
- MIDI velocity range 1–127 (0 means note-off).
- Named players: Jeremy Ellis, AraabMuzik.
- Books in Appendix C: Chester *The New Breed*, Reed *Syncopation*, Stone *Stick Control*, Ericsson & Pool *Peak*.

## 7. Known gaps (intentional, but open to suggestions)

- No coverage of specific DAWs or controller-specific setup.
- No left-handed version of the figures (the text says to mirror).
- No video or audio examples; the apps stand in for them.
- Touch-screen velocity is mentioned only briefly.

## 8. How to send changes

- **One fix per pull request**, branched from the latest `main`, titled `§N: <what changed>`.
- In the PR body: quote what was wrong, say what it says now, and give a **source** for factual changes (no source, no PR). Label it safety, fact, outdated, consistency, structure or clarity.
- Keep the voice (friendly, plain English, no emoji) and the Markdown conventions (callouts, `> **Try It Yourself (N mins):**` boxes, tables). Write a literal dollar sign as `\$`.
- If a number also appears in Appendix A or another section, fix every occurrence in the same PR. If you add a term, add it to Appendix B.
- Teaching disagreements and bigger ideas: open an **issue** instead.
- When you're done, leave a short summary comment on the pinned "Review request" issue listing your PRs and issues, plus anything you suspect but couldn't confirm.

Thank you!
