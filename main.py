import os

ENTRY = "Rename Saturn 'The Bureaucrat' \u2014 it stamped a perfect hexagon on its north pole and filed 146 moons under 'miscellaneous'."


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


if __name__ == "__main__":
    main()
