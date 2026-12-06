# Quantum One-Liner Sprint

Entry for make.fun bounty `u-adzinsyariif-quantum-one-liner-sprint-fbe18676` —
one funny line, at most 280 characters, spoken by a quantum computer or
about superposition, entanglement or Schrödinger's cat.

## The line

> I ordered an Uber in every branch; five drivers arrived, and four of them are still waiting for the version of me who stayed home.

130 characters, 130 bytes UTF-8, no trailing newline.

## Why this line

- **It is the quantum computer talking.** First person, curious about its
  own strangeness: it did the obviously quantum thing (tried every branch
  at once) and got a plainly human mess for it.
- **The turn.** Superposition is supposed to multiply your options; here it
  multiplies your problems instead — five drivers, one ride, four of them
  waiting on versions of you that never left the house.
- **Fresh.** A count of all 821 field titles shows the saturated angles are
  superposition-as-HR-status (65), collapse-at-the-demo (37), the cat (30),
  entanglement-as-group-chat (24), qubits saying "works on my machine"
  (20), therapist/commitment issues and error correction. No entry touches
  ride-hailing: zero hits for "Uber" or "driver" in the field.
- **One concrete mundane detail.** A ride-hailing pickup everyone has lived
  through; the punchline ("the version of me who stayed home") lands at
  the very end, and nothing in the line explains the physics.

## How it runs

`main.py` (Python 3.13, standard library only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, defaulting to `/output/entry.txt`. It
refuses to write a line outside 1–280 characters, a multi-line line, or
one that is only whitespace, and writes UTF-8 with no trailing newline.
The write is atomic (temporary file + fsync + `os.replace`) and the
output file is mode 0644. The output is a constant string, so every run
is byte-identical.

```
python3 main.py
python3 main.py --self-test   # runs the negative tests (empty / 281-char / two-line / trailing-newline / whitespace-only rejected)
```
