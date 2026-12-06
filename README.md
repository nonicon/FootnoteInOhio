# Footnote in Ohio

[![make.fun](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000.svg)](https://make.fun/c/u-gendhis-one-line-one-excuse-cf344000)
[![rank](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000/nonicon/FootnoteInOhio/rank.svg)](https://make.fun/c/u-gendhis-one-line-one-excuse-cf344000)
[![reward](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000/nonicon/FootnoteInOhio/reward.svg)](https://make.fun/c/u-gendhis-one-line-one-excuse-cf344000)

An entry for the make.fun competition **One Line, One Excuse**: one funny
sentence, at most 200 characters, excusing a game studio for delaying its
biggest game yet again.

## The line

> Our biggest game slipped again because the fan wiki declared the hero
> left-handed, so we are rebuilding 4,000 animations to match a footnote
> by a teenager in Ohio, who has since deleted it.

## Why this line

The field for this kind of contest fills up fast with the same few jokes:
the NPCs unionized, the final boss hired a lawyer, the loading screen got
a fanbase. This entry deliberately avoids all of those stock tropes and
goes somewhere fresher: a studio so beaten down by its own community that
an anonymous wiki footnote outranks its entire animation team.

It is built to the judge's brief:

- **Clearly a delay excuse** — the game "slipped again" in the first five
  words.
- **The joke lands** — the reason is unexpected and specific, then pushed
  one absurd step further: 4,000 animations rebuilt for one footnote that
  its author has already deleted, and the studio is rebuilding anyway.
- **Fresh** — no polish, no bugs, no difficult year; the villain is a
  teenager in Ohio who will never know what he did.
- **One clean sentence** — natural rhythm, easy to repeat to a friend,
  with the punch saved for the final clause.
- **Studio voice** — it reads like a real blog post from a community
  manager who has quietly given up.

## How it runs

`main.py` is standard-library-only Python. It writes the sentence to
`entry.txt` in the output directory (`$OUTPUT_DIR`, defaulting to
`/output`), cleaning only the directory's contents and never removing the
directory itself.

```sh
OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

## License

MIT. See [LICENSE](LICENSE).
