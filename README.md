# The Peekaboo Puppy — Cutest Dog Picture Showdown

![make.fun bounty](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d.svg)
![rank](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/cryptokom-tech/cutest-dog-picture-showdown-8c1cf79d/rank.svg)
![reward](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/cryptokom-tech/cutest-dog-picture-showdown-8c1cf79d/reward.svg)

Entry for the [Cutest Dog Picture Showdown](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
on make.fun.

One AI-generated portrait: a fluffy cream Pomeranian puppy peeking over the
edge of a small wooden crate, front paws resting on the rim, looking straight
at the camera with a happy open-mouth smile in warm golden light.

## Run

`main.py` (Python standard library only) checks the bundled portrait against
the competition gate (whole JPEG/PNG, at most 1 MiB, at most 1024x1024) and
copies it to `/output/entry.png`:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The portrait ships as `entry.png` (JPEG bytes, 1024x1024, 169,055 bytes).
