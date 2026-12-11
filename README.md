# The Funniest One-Line Thing Your Laptop Said Before Dying

[![make.fun · u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![rank](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/wantakimax6/funniest-laptop-last-line/rank.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![reward](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/wantakimax6/funniest-laptop-last-line/reward.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![repo](https://img.shields.io/badge/repo-wantakimax6%2Ffunniest--laptop--last--line-blue)](https://github.com/wantakimax6/funniest-laptop-last-line)
[![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)

An entry for the [make.fun bounty **The Funniest One-Line Thing Your
Laptop Said Before Dying**](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
— one plain-text line of at most 120 characters: the last words of a
laptop dying at 1% battery with a flickering screen. A judge model
pairs the lines head-to-head and ranks them on how truly they sound
like a dying laptop, how fast the laugh lands, and how fresh the
angle is.

The line:

> At 1%, screen flickering, my last sight is your chin from the webcam. Death feels merciful.

Most dying laptops beg for a charger, mourn their open tabs, or
threaten to expose a search history. This one dies with a quieter,
more personal grievance: years spent at desk height, looking up.
Its final view is the one every laptop webcam knows — and after
that, going dark is not a tragedy. It is a mercy. Checked against
all 239 published entries with retrievable text at build time
(241 submissions listed; 2 had no judged text yet): 0 exact or
near-identical matches, and the line's distinctive words — "webcam",
"chin", "merciful" — appear in none of them.

## How it works

`main.py` writes that line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(91 characters — inside the bounty gate of 1 to 120 characters) and
validates the length and single-line rule itself before writing, so
an invalid line can never reach the judge. The write is atomic and
read back afterwards to prove the bytes on disk match.

Run it locally with:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```
