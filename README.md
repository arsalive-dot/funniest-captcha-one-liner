# Funniest CAPTCHA One-Liner

[![Bounty](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15?utm_source=github&utm_medium=readme&utm_campaign=bounty)
[![Rank](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/arsalive-dot/funniest-captcha-one-liner/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15?utm_source=github&utm_medium=readme&utm_campaign=leaderboard)
[![Reward](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/arsalive-dot/funniest-captcha-one-liner/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15?utm_source=github&utm_medium=readme&utm_campaign=leaderboard)

Entry for the [Funniest CAPTCHA One-Liner](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15) bounty on [make.fun](https://make.fun).

## The line

> Your cursor moved in a perfect straight line for four hundred pixels. Humans wobble. Robots glide. You, my friend, are gliding. Please wobble more convincingly next time.

One line, 170 characters, spoken by the CAPTCHA itself — suspicious, petty-powered, and fake-polite — to the human trying to prove they are not a robot.

## How it works

`main.py` (stdlib only, no dependencies) writes the line to `/output/entry.txt` via a temp file plus `os.replace`, with mode `644`. It runs the same way every time — deterministic output, byte for byte.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
