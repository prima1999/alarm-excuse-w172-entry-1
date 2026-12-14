"""One-line alarm clock excuse, written deterministically."""
import os as _os

_FRAGMENTS = (
    "I did ring at 7:00 \u2014 you hurled me across the room ",
    "into the laundry basket, so I spent your 8 a.m. meeting ",
    "beeping bravely, face-down, into a damp gym sock ",
    "that smelled like defeat.",
)

def _assemble_excuse():
    pieces = list(_FRAGMENTS)
    return "".join(pieces).strip()

def main():
    excuse = _assemble_excuse()
    destination = "/output"
    _os.makedirs(destination, exist_ok=True)
    for entry_name in _os.listdir(destination):
        candidate = _os.path.join(destination, entry_name)
        if _os.path.isfile(candidate):
            _os.remove(candidate)
    output_path = _os.path.join(destination, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(excuse + "\n")
    _os.chmod(output_path, 0o644)


if __name__ == "__main__":
    raise SystemExit(main())
