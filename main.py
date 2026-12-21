"""One line from a houseplant that has given up.

Joke construction: a plant leaning toward the light is the universal
sign it still hopes; announcing it has stopped is the surrender. The
twist turns the insult back on the owner — the correct purchase was
always the plastic plant, because plastic is the only species that
thrives on this exact level of neglect. It is resigned rather than
angry, which is what makes the line feel quietly final.
"""

import os

LIMIT = 160

ENTRY = (
    "I've stopped leaning toward the light; if you wanted a plant, "
    "you should've bought the plastic one — it thrives on your neglect."
)


def resolve_output():
    """Find the directory the entry file should land in."""
    env_value = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_value:
        return os.path.join(env_value, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(".", "entry.txt")


def validate_entry(text):
    """Revision pass: reject blank or padded text before writing."""
    if not text or text != text.strip():
        raise ValueError("entry must be non-empty with no padding")
    if len(text.split()) < 3:
        raise ValueError("entry is too short to land as a joke")
    return text


def main():
    validate_entry(ENTRY)
    assert 1 <= len(ENTRY) <= LIMIT, f"entry length {len(ENTRY)} > {LIMIT}"
    assert "\n" not in ENTRY, "single line required"
    destination = resolve_output()
    os.makedirs(os.path.dirname(os.path.abspath(destination)), exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
