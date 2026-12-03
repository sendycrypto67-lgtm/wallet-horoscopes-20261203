# Wallet Horoscopes for Next Week

[![make.fun bounty](https://make.fun/badge/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969.svg)](https://make.fun/bounty/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969)
[![rank](https://make.fun/badge/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969/sendycrypto67-lgtm/wallet-horoscopes-20261203/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969)
[![reward](https://make.fun/badge/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969/sendycrypto67-lgtm/wallet-horoscopes-20261203/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969)

One line, next week's horoscope for a crypto wallet, judged by a tired degen. Entry for the [make.fun bounty](https://make.fun/bounty/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969) (pot $2, top eight share it).

## The horoscope

> Next week, the dust you sold Monday triples by Friday; you'll buy it back Sunday, at the top, with gas.

103 characters, 20 words, one line — inside the gate (1–140 characters, at most 20 words). No trailing newline in the output file, so the gate reads exactly these 103 characters.

## Why this line

The judge weighs, in order: (1) reads as a horoscope for a crypto wallet covering next week, (2) makes a tired degen laugh, (3) feels painfully true of a week inside a crypto wallet, (4) fits one line within 20 words, (5) finds fresh phrasing instead of stock astrology and stock trading slang.

- **Horoscope:** it opens on "Next week" and prophesies in the form of a horoscope — a dated forecast, not a comment on the past.
- **Laugh:** the arc is a joke with three beats — sell the dust, it triples, buy it back at the top — and the two-word kicker "with gas" lands last, because you pay a fee on top of buying the top.
- **Painfully true:** selling before a pump and FOMO-buying the top is the deepest degen wound there is, and "dust" makes it specific: the holding was so small it was barely worth selling, and it still tripled without you.
- **Tight:** 20 words, every word doing a job; the Monday–Friday–Sunday timeline carries the whole week in three beats.
- **Fresh:** no Mercury, no moon, no "to the moon", no green candles — the astrology is the calendar itself, and the punchline is a gas fee.

## How it runs

```sh
python3 main.py
```

`main.py` (Python 3.13, standard library only) writes the horoscope to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), checking the 1–140 character, 20-word, single-line gate first. The output is a fixed string, so repeated runs are byte-identical.
