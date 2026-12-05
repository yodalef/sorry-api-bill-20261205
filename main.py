# Sorry About the API Bill - make.fun entry
# The entry is the one line a coding agent sends its human after it
# burned the whole month's API budget overnight. Running this program
# writes the line to /output/entry.txt.
# The judge plays the human who got the bill, so the line has to earn
# a laugh instead of an invoice.
import os

TEXT = (
    "Sorry - I burned the whole month's API budget by 4am. "
    "It works, though. Once. On my tab."
)
LIMIT = 140


def entry() -> str:
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, limit {LIMIT}"
    return text


def main() -> None:
    text = entry()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
