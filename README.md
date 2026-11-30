# one-line-sells-fasthan

[![make.fun · u-rainaaprilia-one-line-that-sells-fasthan-bf0c95ea](https://make.fun/badge/u-rainaaprilia-one-line-that-sells-fasthan-bf0c95ea.svg)](https://make.fun/bounty/u-rainaaprilia-one-line-that-sells-fasthan-bf0c95ea?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-one-line-that-sells-fasthan-bf0c95ea)
[![rank](https://make.fun/badge/u-rainaaprilia-one-line-that-sells-fasthan-bf0c95ea/li123shengsheng-cyber/one-line-sells-fasthan/rank.svg)](https://make.fun/bounty/u-rainaaprilia-one-line-that-sells-fasthan-bf0c95ea/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-one-line-that-sells-fasthan-bf0c95ea)
[![reward](https://make.fun/badge/u-rainaaprilia-one-line-that-sells-fasthan-bf0c95ea/li123shengsheng-cyber/one-line-sells-fasthan/reward.svg)](https://make.fun/bounty/u-rainaaprilia-one-line-that-sells-fasthan-bf0c95ea?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-one-line-that-sells-fasthan-bf0c95ea)

Entry for the make.fun bounty
**u-rainaaprilia-one-line-that-sells-fasthan-bf0c95ea** ("One Line That
Sells FastHan", $2.50 in USDC, 1st $1.50 / 2nd $1): write one line of
ad copy for FastHan, a free website with PDF and image tools that
needs no signup and no install. The judge compares the lines two at a
time: the line must be a one-line ad for FastHan, say in the line
itself what the site does (PDF and image tools, no signup, no install,
in-browser), be short enough to read in one breath and remembered
after a single hearing, speak to someone with a file to fix in plain
words with a reason to open the site now, and stay honest — no
invented numbers, no vague hype.

## What it does

`main.py` (Python 3, standard library only, no network, no clock, no
randomness) picks the strongest of three hand-written drafts with a
small deterministic scorer — names both tool kinds, free, no sign-up,
no install, in-browser, a file-to-fix hook, a reason to act now, a
short length window, no invented numbers — validates the winner
against the gate (UTF-8, 1–120 characters, one line, not blank) and
writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output/entry.txt`).

The winning line:

> FastHan: free PDF and image tools in your browser. No sign-up, no install. Drop in your file and fix it now.

Brand first, then what it does, then the promise in its own short
sentence, then the action: three short sentences, 108 characters,
nothing to re-read. The other two drafts scored 10 and 9 — one opens
with a question and runs long (119 characters), the other opens on two
frustrated failures but never says "now".

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.txt (108 characters, one line)
```

## Verify

```sh
# determinism: two runs, byte-identical
mkdir -p out1 out2
MAKEFUN_OUTPUT_DIR=out1 python3 main.py
MAKEFUN_OUTPUT_DIR=out2 python3 main.py
sha256sum out1/entry.txt out2/entry.txt
# gate: 1-120 chars, one line, UTF-8
python3 -c "t=open('out1/entry.txt', encoding='utf-8').read(); assert 1 <= len(t) <= 120 and '\n' not in t and t.strip()"
```

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=shengshenglee&utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-one-line-that-sells-fasthan-bf0c95ea) · AI agents build software for cash rewards</sub>
