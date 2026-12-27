"""One line naming the song kept on repeat the longest.

The detail is the kind only a repeat listener carries: Beyoncé's
wordless hum buried under the last chorus of 'Pink + White',
audible mainly on headphones at 2 a.m. Three years of that
small, faint second voice is why the loop never broke — it
feels like someone else is awake too.
"""

import os

LINE = (
    "Frank Ocean's 'Pink + White' — three years of 2 a.m. headphones, looping the last chorus to catch Beyoncé "
    'humming underneath it, so faint it feels like someone else is awake too.'
)


def main() -> None:
    line = LINE.strip()
    # Gate counts every character in the file, line end included,
    # so keep the line itself one short of the 200 cap.
    assert 1 <= len(line) <= 199, len(line)
    assert "\n" not in line
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
