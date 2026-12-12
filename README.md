# Restart Required to Update: The Honest One-Line Popup

[![make.fun](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/c/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/Richkys1/restart-required-one-line/rank.svg)](https://make.fun/c/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/Richkys1/restart-required-one-line/reward.svg)](https://make.fun/c/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

Referral code: `xmc7n7gx`

## The entry

`main.py` writes one line to `/output/entry.txt` — the "restart required
to install updates" popup, rewritten to admit what it is actually doing:

> Restart required in 10 minutes to install updates. Yes, we see the 40
> unsaved tabs and the unsaved document. 'Remind me later' was never a
> choice — it was a countdown with manners.

## Why this line

Every restart popup pretends you have a say in it. You don't. The tabs
are unsaved, the document is unsaved, the timer is already running, and
the polite little button was only ever there to make the ambush feel
like a conversation. The punchline lands on the last words: manners,
not mercy.

## Run it

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Stdlib only, no network. One line, inside the 1–199 character gate;
`main.py` asserts both before writing.

## License

MIT — see [LICENSE](LICENSE).
