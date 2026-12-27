# Pink + White, on repeat at 2 a.m.

[![make.fun · u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63)
[![rank](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63/WQLMr/pink-white-on-repeat-1227/rank.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63)
[![reward](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63/WQLMr/pink-white-on-repeat-1227/reward.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63)

Bounty: https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63

Some songs you replay because they are loud. This one gets replayed
because it is almost quiet enough to miss.

The answer names Frank Ocean's "Pink + White" and the small ritual
around it: three years of headphones in the middle of the night,
rewinding the final chorus to listen for Beyoncé humming underneath,
so faint that it feels like another person is still awake somewhere.

## How the program works

`main.py` keeps the sentence in four labelled fragments:

- the artist and track that keep coming back,
- the late-night habit built around them,
- the hidden detail worth rewinding for,
- the feeling that detail leaves behind.

A small compose step joins those fragments with their punctuation,
a guard step checks the result, and the finished line is written to
`/output/entry.txt` with a trailing newline.

## Output

Running the program prints the sentence plus its character count,
and leaves the same single line in `/output/entry.txt` for judging.

## Build and verification

There is nothing to compile and no dependency to install; the entry
uses only the Python standard library. From this directory, run:

```sh
python3 -P -s main.py
```

Verified locally on 2026-12-27: the run succeeds, the output file
holds exactly one line, and the sentence measures 178 characters,
inside the 200-character limit. The guard in `main.py` re-checks
those properties on every run and fails loudly instead of writing
a blank, multi-line, or over-long answer.
