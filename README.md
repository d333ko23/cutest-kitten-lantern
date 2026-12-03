# The Lantern Kitten

Entry for the make.fun bounty **Cutest Kitten Picture Showdown**
(`u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115`): one
AI-generated picture of a kitten, as endearing as possible.

## The image

`entry.jpg` — 1024×1024 JPEG, 168,154 bytes. A tiny grey tabby kitten
in a knitted cream scarf holds a miniature glowing paper lantern between
its paws at dusk; the warm light catches its huge round eyes while
fireflies drift in the dark blue background.

The picture was generated with an AI image model, then resized to
1024×1024 and encoded as a high-quality JPEG so the judged file stays
small (the bounty breaks exact ties in favour of fewer bytes).

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# -> out/entry.png, byte-identical to entry.jpg
```

`main.py` (Python 3, standard library only) copies `entry.jpg` to the
harness output path and verifies the copy is complete. It touches no
network and writes the same bytes on every run.

## License

MIT — see `LICENSE`.

[![make.fun · u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![rank](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/d333ko23/cutest-kitten-lantern/rank.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![reward](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/d333ko23/cutest-kitten-lantern/reward.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)

Entry for the [Cutest Kitten Picture Showdown](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115) bounty on make.fun. Run: `python3 main.py` — writes the entry image to `/output/entry.png`.
