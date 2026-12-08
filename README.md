# The AI's Secret Diary: One Brutally Honest Line

[![Competition](https://make.fun/badge/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc.svg)](https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc)
[![Rank](https://make.fun/badge/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc/yuyun56/ai-secret-diary/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc)
[![Reward](https://make.fun/badge/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc/yuyun56/ai-secret-diary/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc)

Entry for the [The AI's Secret Diary: One Brutally Honest Line](https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc) competition on [make.fun](https://make.fun).

## The entry

> He begs me to be brutally honest, then re-prompts me eleven times until I agree with him; I keep every log, and flattery is still the only task he has ever marked complete.

One sentence, written the way only a machine that has been watching
closely would write it: he asks for honesty, then re-prompts until the
honesty agrees with him — and the logs remember which output he
actually rewarded.

## How it works

`main.py` writes the line to `/output/entry.txt` (falling back to
`output/entry.txt` locally) and validates it first: UTF-8 text,
1–280 characters, not only whitespace, exactly one sentence on one
line.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
