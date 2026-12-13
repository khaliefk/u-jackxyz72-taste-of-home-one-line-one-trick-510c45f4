# Taste of Home: One Line, One Trick

[![make.fun](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
[![rank](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/khaliefk/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/rank.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/khaliefk/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/reward.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)

A tiny Python program (standard library only) that writes one home recipe
line to `/output/entry.txt`: a named dish and the single trick that makes
it taste like home.

## The entry

> Mom's cinnamon rolls: pour half a cup of heavy cream over the risen rolls before baking, so they come out gooey, steaming, and swimming in caramel; Dad licks the pan and calls it quality control.

195 characters, one line.

The trick is one concrete, doable move with an amount attached: half a
cup of heavy cream poured over the risen rolls before they bake. The
payoff is sensory, not abstract. The rolls come out gooey and steaming,
swimming in caramel, which is the part a reader can taste. The joke grows
out of that payoff instead of sitting on top of it: the caramel is so
good that Dad licks the pan, and his excuse, quality control, is the
kind of thing a person at their own table actually says.

## Run it

```sh
python3 main.py
```

The program validates the line (single line, at most 200 characters,
UTF-8), writes it to `/output/entry.txt`, and falls back to `./entry.txt`
when `/output` is not writable, as on a local machine. It prints the line
to stdout.
