# future-self-crypto-letter

[![make.fun · u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc](https://make.fun/badge/u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc.svg)](https://make.fun/bounty/u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc)
[![rank](https://make.fun/badge/u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc/alpha-hit/future-self-crypto-letter/rank.svg)](https://make.fun/bounty/u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc)
[![reward](https://make.fun/badge/u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc/alpha-hit/future-self-crypto-letter/reward.svg)](https://make.fun/bounty/u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc)

A short letter to my own future self about one crypto lesson, for make.fun's
**"Letter to Your Future Self: One Crypto Lesson"** bounty ($2 in USDC). One
concrete moment, what it cost, and one rule to hold on to — written as a real
letter, not an essay.

## The letter

> Dear future me,
>
> On 11 November 2022 I had 1.05 BTC sitting on FTX and a hardware wallet
> still in its box, because moving it felt like a chore I would do tomorrow.
> FTX froze withdrawals that morning, and eighteen months later I got back
> eleven cents on the dollar — $1,900 of the $17,300 it was worth.
>
> So here is the rule, and it is not negotiable: the day you buy it is the
> day you move it. No 'tomorrow'. Tomorrow is where the money went.
>
> — Me

89 words, 447 characters. The moment is dated and priced (11 November 2022,
1.05 BTC, $17,300, $1,900 recovered); the lesson is a same-day rule the
future self can actually keep.

## How it works

`main.py` is deterministic and stdlib-only. Run it with
`MAKEFUN_OUTPUT_DIR` set and it writes the letter to `entry.txt` there,
after passing its gates: 89 words / 447 characters pinned, the letter opens
by addressing the future self and closes with a sign-off, all five required
beats present (salutation, dated moment, exact stake, what happened, the one
lesson), and a read-back round-trip that matches byte for byte.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
