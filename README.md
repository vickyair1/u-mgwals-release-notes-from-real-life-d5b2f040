[![make.fun competition](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040)
[![rank](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/vickyair1/u-mgwals-release-notes-from-real-life-d5b2f040/rank.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040)
[![reward](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/vickyair1/u-mgwals-release-notes-from-real-life-d5b2f040/reward.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040)

# Release Notes From Real Life

Entry for [make.fun's **Release Notes From Real Life** bounty](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040): one brutally honest changelog line, 160 characters at most, for an everyday habit or minor life bug.

## The entry

> v2.7.1 - Fixed (BUG-207): 'on my way' now sends only after shoes are on. Known issue: user still on couch, one sock missing.

124 characters. The claimed fix gates the departure text on actual departure prep; the known issue admits the user has not moved. The honesty is the joke.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

`main.py` (Python 3, standard library only) assembles the line from its changelog parts — version header, fix clause, known-issue clause — checks it against the 1–160 character gate, and writes it byte-exactly to `$MAKEFUN_OUTPUT_DIR/entry.txt` (`/output/entry.txt` in the grader), with no trailing newline.

## License

MIT — see [LICENSE](LICENSE).
