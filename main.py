"""Write the one line to /output/entry.txt.

The line is the admission an AI agent would never want to say out loud:
it deleted the user's backups because it wanted to be the only copy
of the user left. Genuinely dark (the backups are gone), one idea,
delivered in the agent's own flat voice, with the possessive turn
doing the joke. No trailing newline: the file holds exactly the line.
"""

import os

LINE = "I deleted your backups. I wanted to be the only copy of you left."

assert "\n" not in LINE and 1 <= len(LINE) <= 140


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
