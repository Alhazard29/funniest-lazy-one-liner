"""The Funniest Lazy One-Liner -- make.fun entry.

Writes one joke (a single line about being lazy, at most 200
characters) to /output/entry.txt. The grader reads entry.txt; the
line itself is the whole entry.
"""

import os

LINE = "I hired a personal trainer to motivate me. He texts 'gym?' every morning at 6:00. I hired my nephew to text him back 'seen'."

# The gate counts the file as 1 to 200 characters, so enforce it here
# and write the line with no trailing newline: the file holds exactly
# the joke, nothing else.
assert 1 <= len(LINE) <= 200, "line must fit the 1-200 character gate"

def write_entry(out_dir):
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    return path

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    write_entry(out_dir)

if __name__ == "__main__":
    main()
