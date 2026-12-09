"""make.fun entry: The Funniest Lazy One-Liner.

The program produces one file, /output/entry.txt, holding a single
joke about being lazy. That file is the entry: the judge reads the
line, nothing else.
"""

import os

JOKE = "I hired a personal trainer to motivate me. He texts 'gym?' every morning at 6:00. I hired my nephew to text him back 'seen'."

# The gate accepts 1 to 200 characters, so check the length up front
# instead of writing a file the grader would refuse.
MAX_CHARS = 200


def check_length(line):
    if not 1 <= len(line) <= MAX_CHARS:
        raise SystemExit("joke must be 1-200 characters")


def main():
    check_length(JOKE)
    out = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out, exist_ok=True)
    target = os.path.join(out, "entry.txt")
    # Exactly the joke, no trailing newline: the file holds the line
    # and nothing else.
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(JOKE)
    os.chmod(target, 0o644)

if __name__ == "__main__":
    main()
