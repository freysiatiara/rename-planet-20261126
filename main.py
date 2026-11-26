import os

ENTRY = "Rename Saturn 'The Bureaucrat' \u2014 it stamped a perfect hexagon on its north pole and filed 146 moons under 'miscellaneous'."


def _validate_written(path, text):
    """Read back the written file and verify it round-trips exactly.

    Raises SystemExit with a clear message on any mismatch, so a bad
    write is never silently accepted as a valid entry.
    """
    expected = text.encode("utf-8")
    try:
        with open(path, "rb") as f:
            raw = f.read()
    except OSError as exc:
        raise SystemExit(f"read-back failed for {path}: {exc}") from exc
    if raw != expected:
        raise SystemExit(
            f"read-back mismatch for {path}: wrote {len(expected)} bytes, "
            f"read {len(raw)} bytes"
        )
    try:
        decoded = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise SystemExit(f"read-back is not valid UTF-8 for {path}: {exc}") from exc
    if decoded != text:
        raise SystemExit(f"read-back text differs from entry for {path}")
    if "\n" in decoded or "\r" in decoded:
        raise SystemExit(f"read-back contains a line break for {path}")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in decoded):
        raise SystemExit(f"read-back contains a control character for {path}")


def resolve_output_path():
    entry_output = os.environ.get("ENTRY_OUTPUT")
    if entry_output:
        return entry_output
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        base = os.environ.get(var)
        if base:
            return os.path.join(base, "entry.txt")
    return "/output/entry.txt"


def main():
    line = ENTRY
    if not (1 <= len(line) <= 200):
        raise ValueError("entry must be 1-200 characters")
    if not line.strip():
        raise ValueError("entry must not be whitespace-only")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    path = resolve_output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(path, 0o644)
    _validate_written(path, line)


if __name__ == "__main__":
    main()
