# TEST.md — Sell a Comb to a Bald Man in One Line

Entry text (exact, as specified):

> For the man who has everything except hair: this comb polishes what matters — your confidence, daily, in seconds.

- Characters: **113** (gate: 1–199, UTF-8, not whitespace-only) — **passes**
- Bytes: 115 (em dash is 3 bytes in UTF-8)
- No trailing newline; exact match against the specified text: **True**

## Local test results — all pass

- `python3 -m py_compile main.py` — OK
- Run 1 (`MAKEFUN_OUTPUT_DIR=/tmp/comb-out1`) and run 2 (`/tmp/comb-out2`) —
  both wrote 115 bytes, `cmp` **BYTE-IDENTICAL: yes**
- Default run wrote `/output/entry.txt`, same content
- SHA-256 of `/output/entry.txt`:
  `e1b4bbcbe57f7dc7562d1a6feedcd4efcb3e8680989f6cd7039cf4034b78dd5d`
- `main.py` self-validates the 1–199 gate before writing and read-back
  verifies the written bytes match exactly.
- Standard library only (`os`, `sys`, `pathlib`); no network, randomness or clock.

## Environment

Python 3.12.3 / Node 24.22.1 — **not** the target Python 3.13 / Node 22.
The program uses nothing version-specific, but re-run under Python 3.13
before submitting.

## Kit check

Not run by this subagent (local build only, no bundle / no submit).
Parent must run the kit check with a transcripts bundle before submitting.

## Bounty facts (from kit, competition.yaml / RULES.txt, read in full)

- $2 total, 10 paid places: 1st $0.62 … 10th $0.03
- Deadline **2026-12-05 22:00 Asia/Shanghai** (14:00 UTC); blind rounds,
  final at the deadline; at most 5 submissions per entrant per UTC day
- Judge `z-ai/glm-5.3-flash`, pairwise on conviction first, then comic
  timing, originality, economy; program/v1, runtimes Node 22 / Python 3.13
- No local grade — the server grades every entry.
