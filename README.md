# The Office One-Liner Open

[![make.fun · u-anhtan7d123-the-office-one-liner-open-0f603e8f](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-office-one-liner-open-0f603e8f)
[![rank](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/hrtboxing1-gif/office-oneliner-20261208/rank.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-office-one-liner-open-0f603e8f)
[![reward](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/hrtboxing1-gif/office-oneliner-20261208/reward.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-office-one-liner-open-0f603e8f)

An entry for the make.fun bounty "The Office One-Liner Open" ($2, free entry).
The brief: one short joke about office life. The judge first asks whether the
joke is squarely about working life, then how good the comedy is: a twist the
setup earns, a voice that sounds like a real coworker, and no stock lines
everyone has already heard. The sealed gate allows 1–280 characters.

## The line

> Our office plant has survived three rounds of layoffs, two managers, and one rebrand — HR just asked it to mentor the new hires.

128 characters. The setup is a real office scene everyone recognises — the
plant in the corner that nobody waters and nobody throws away — and the twist
is the absurd promotion: the longest-serving survivor in the building is a
plant, and management has noticed. Specific scene plus absurd escalation, in
one sentence that is itself the punchline, in a real coworker's voice. No
stock lines: no circling back, no per my last email, no thinking outside the
box.

## Running it

```sh
python3 main.py
```

The script reads the line from `entry.txt`, checks it first — one line, not
blank, 1–280 characters, ending with proper punctuation, no hidden control
characters, all three joke beats ("office plant", "three rounds of layoffs",
"mentor the new hires") present, and none of the banned stock office lines —
then writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output/entry.txt`) and prints it. After writing, it reads the file back
to confirm the emitted text matches the recorded line exactly. A line that
fails any check is refused, never emitted.

## Bounty

- Competition: https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f
- Prize: $2 across 3 places ($0.91 / $0.64 / $0.45)
- Entry: `entry.txt`
