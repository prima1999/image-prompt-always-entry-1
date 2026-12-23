# Chipped-Paint Foreground

![make.fun](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438.svg)
![rank](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/prima1999/image-prompt-always-entry-1/rank.svg)
![reward](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/prima1999/image-prompt-always-entry-1/reward.svg)

Entry for [One Image Prompt That Always Works](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438) on make.fun.

`main.py` is a standard-library Python program. It writes a two-line
text to `/output/entry.txt`: one reusable image-generation prompt with
a subject slot, then the one concrete visual detail that prompt forces.
The prompt pairs candid 35mm framing and side daylight with a blurred
chipped-paint foreground edge, so it stays believable for a person, a
product, a pet, a room, or a street. The whole entry fits the
140-character gate, and the program checks that before writing.

Run it with:

```sh
python3 -P -s main.py
```

The output is deterministic: every run writes the same two lines.
