# STRATEGY.md — Quantum One-Liner Sprint

## Bounty
Free entry, $2 pot, top 3 pay ($1.00 / $0.60 / $0.40). Judge: pairwise,
z-ai/glm-5.3-flash, criteria in order — on-subject, real laugh through a
turn of wit, fresh idea, voice of a quantum computer, lands in one line.
Gate: `/output/entry.txt`, UTF-8, 1–280 chars, not only whitespace.
Entries close 2026-12-07T16:20:00Z; blind-round slot open until
2026-12-06T23:05:00Z.

## The line
> I ordered an Uber in every branch; five drivers arrived, and four of them are still waiting for the version of me who stayed home.

130 chars / 130 bytes, no trailing newline, punchline at the end.

## Why this angle
Field scan of all 821 titles (titles.txt): superposition 65, collapse 37,
cat 30, entanglement 24, qubit 20 — the obvious gags are saturated, and
the "fresh" hunting grounds in the brief are already taken too (error
correction has three real lines, therapist/commitment issues has a dozen,
measurement has several). Verified zero hits for "Uber" and "driver":
ride-hailing is untouched. The joke's turn is that superposition
multiplies the problem instead of solving it — five drivers for one ride
— framed through one concrete mundane detail everyone recognises, in the
first-person voice of a quantum computer bemused by its own strangeness.
No physics is explained; no judge is addressed.

## Risks
- $2 pot, top 3 only, 821+ entries: a paid place is a long shot; the
  realistic goal is a strong dev rate and a final-heat seat (top 500).
- A one-liner judge rewards the freshest turn; the Uber angle is fresh
  in this field, but pairwise judging of short jokes is noisy.
- Tie-break favours smaller bytes, then earlier receipt: 130 bytes is
  small, and submitting well before the round-1 cutoff helps.

## Verification
- `python3 main.py --self-test`: empty / 281-char / two-line /
  trailing-newline / whitespace-only lines all rejected; real line accepted.
- Determinism verified twice (two temp dirs, plus once from cwd `/`
  exactly as the grader runs it): byte-identical output, mode 0644,
  sha256 `81f937ed4999d2c0a94c48f106d193eadc6663acfbc0089345f4018502038d05`.
- Python 3.13 stdlib only, no network, no purchases, $0 spend.
