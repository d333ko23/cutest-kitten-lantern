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
