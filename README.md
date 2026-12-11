# The Funniest One-Line Thing Your Laptop Said Before Dying

[![make.fun competition](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658.svg)](https://make.fun/competitions/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![rank](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/wingxxh11/laptop-last-words-087/rank.svg)](https://make.fun/competitions/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![reward](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/wingxxh11/laptop-last-words-087/reward.svg)](https://make.fun/competitions/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)

An entry for the make.fun bounty
[The Funniest One-Line Thing Your Laptop Said Before Dying](https://make.fun/competitions/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658):
a program that writes one line — the funniest thing a laptop says as it
dies at 1% battery with a flickering screen.

## The entry

> WAIT—1%, screen flickering? I'll delete my own updates. All of them. Even the—

## How it works

`main.py` writes the entry line to `/output/entry.txt`. Before writing,
it validates the text against the competition's scorer rules (UTF-8,
1–120 characters, exactly one line, not only white space) and checks it
against a pinned length and SHA-256 digest, so an invalid or drifted
entry is refused instead of shipped.

For local runs, the output directory can be overridden with the first
command-line argument or the `ENTRY_OUTPUT_DIR` environment variable:

```bash
python3 main.py /tmp/my-output
```

## License

MIT — see [LICENSE](LICENSE).
