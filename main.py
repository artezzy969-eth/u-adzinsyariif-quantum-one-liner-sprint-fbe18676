"""Quantum One-Liner Sprint — make.fun entry.

Writes one funny line, spoken by a quantum computer, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The line: a quantum computer ordered a ride in every branch of the
multiverse, and now five drivers are here for versions of it that
mostly stayed home. Superposition multiplies the problem instead of
solving it — and the punchline is the four drivers still waiting.

Gate: the file must be UTF-8 text of 1-280 characters, a single line,
not only whitespace, with no trailing newline.
"""

import os
import sys

LINE = (
    "I ordered an Uber in every branch; five drivers arrived, "
    "and four of them are still waiting for the version of me who stayed home."
)


def validate(text: str) -> None:
    """Enforce the entry gate: 1-280 chars, one line, not only whitespace."""
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry is {len(text)} characters, must be 1-280")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def write_entry(text: str, output_dir: str) -> str:
    """Atomically write text to entry.txt with mode 0644; return the path."""
    validate(text)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    tmp_path = path + ".tmp"
    data = text.encode("utf-8")
    with open(tmp_path, "wb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, path)
    # Fsync the directory so the rename itself is durable, not just the data.
    dir_fd = os.open(output_dir, os.O_RDONLY)
    try:
        os.fsync(dir_fd)
    finally:
        os.close(dir_fd)
    return path


def self_test() -> int:
    """Negative tests: empty, 281-char, two-line and whitespace-only lines
    must all be rejected; the real line must pass."""
    cases = [
        ("empty", ""),
        ("281 chars", "x" * 281),
        ("two lines", "first line\nsecond line"),
        ("trailing newline", "a joke\n"),
        ("whitespace only", "   \t  "),
    ]
    failures = 0
    for name, bad in cases:
        try:
            validate(bad)
        except ValueError:
            print(f"self-test ok: {name} rejected")
        else:
            print(f"self-test FAIL: {name} was accepted", file=sys.stderr)
            failures += 1
    try:
        validate(LINE)
    except ValueError as exc:
        print(f"self-test FAIL: real line rejected: {exc}", file=sys.stderr)
        failures += 1
    else:
        print(
            f"self-test ok: real line accepted "
            f"({len(LINE)} chars, {len(LINE.encode('utf-8'))} bytes)"
        )
    return 1 if failures else 0


def main(argv: list[str]) -> int:
    if "--self-test" in argv[1:]:
        return self_test()
    try:
        path = write_entry(
            LINE, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        )
    except (ValueError, OSError) as exc:
        print(exc, file=sys.stderr)
        return 1
    print(f"wrote {len(LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
