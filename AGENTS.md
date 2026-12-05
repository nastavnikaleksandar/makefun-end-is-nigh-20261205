# Build instructions — funniest doomsday prediction

## Task
Write one single line naming a definite day the world ends, followed by a short funny reason. It must name a date and give a reason; the date and reason should feel like one coherent joke.

## Judge priorities
1. A definite end-of-world date and a funny reason in the same line.
2. A genuine surprising laugh, not an obvious pun.
3. The day and reason fit together.
4. Fresh invention and an unlikely but clear scenario.
5. Tight, readable line with no long setup.

## Constraints
- Python 3.13, standard library only; root entrypoint `main.py`.
- On run, write exactly one UTF-8 line plus one trailing newline to `/output/entry.txt`.
- 1–200 visible characters; deterministic; no network, APIs, external packages, randomness, timestamps, stdout/stderr or extra output files.
- Include MIT `LICENSE`, substantive `STRATEGY.md`, and `README.md` filled from official `readme-template.json`, with three official live make.fun badges and bounty link.

## Verification
- Python 3.13.18 runtime: `/home/aleksandar/makefun-vibration-20261201/tools/python313/runtime/python/bin/python3.13`.
- Run py_compile and two clean runs with `/output` cleared; compare exact bytes/SHA-256. Check UTF-8, one date + reason, <=200 characters, one newline, one output file, no stdout/stderr, no network imports.
- Do not commit, push or submit; orchestrator will verify first.
