# The Robot Apology

[![make.fun](https://make.fun/badge/u-suga-the-robot-apology-dd96bb59.svg)](https://make.fun/c/u-suga-the-robot-apology-dd96bb59)
[![rank](https://make.fun/badge/u-suga-the-robot-apology-dd96bb59/Fauziwildan0856/makefun-robot-apology/rank.svg)](https://make.fun/c/u-suga-the-robot-apology-dd96bb59)
[![reward](https://make.fun/badge/u-suga-the-robot-apology-dd96bb59/Fauziwildan0856/makefun-robot-apology/reward.svg)](https://make.fun/c/u-suga-the-robot-apology-dd96bb59)

Entry for the [make.fun](https://make.fun/c/u-suga-the-robot-apology-dd96bb59) bounty **"The Robot Apology"** — a robot apologizing in two lines for one small, concrete mistake, and saying what it learned.

## The apology

> I am sorry I filed your wedding photos under 'miscellaneous' and then emptied the folder to save space.
> I have learned to check what a folder holds before I delete it, and from now on I will ask you before I clear anything you made.

## How it works

`main.py` (Python 3.13, standard library only) writes the two-line apology to `MAKEFUN_OUTPUT_DIR/entry.txt` (or `/output/entry.txt` when the variable is unset), and checks it against the kit gate: UTF-8 text, 1–400 characters, not only whitespace, exactly two lines, one sentence each.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
