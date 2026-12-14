[![make.fun · u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/Maden091/product-photo-prompt/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/Maden091/product-photo-prompt/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

# The Product-Photo Prompt Formula

Entry for the make.fun bounty **"The Product Photo Prompt Formula"**:
a program that prints a six-slot formula for AI product-photo
prompts, the copy-paste line, a filled-in example, and fixes for the
three ways these prompts usually break.

## The formula

Weak product prompts fail with adjectives where decisions should be.
The formula forces six concrete choices, in order:

1. **PRODUCT** — material + finish + colour + the detail that sells it
2. **SURFACE** — what it sits on and what is behind it, named
3. **LIGHT** — direction + quality + where the shadow falls
4. **CAMERA** — angle + distance + what must stay sharp
5. **LAYOUT** — aspect ratio + where the empty space goes
6. **NEVER** — text, logos, hands, extra products, listed not implied

Copy-paste line:

```
[PRODUCT] on [SURFACE], [LIGHT], [CAMERA], [LAYOUT]. Never: [NEVER].
```

The program also prints the line filled in for a frosted amber serum
bottle, plus fixes for a warped label, a pasted-on look, and a scene
that steals the shot.

## Run

```sh
python3 main.py
```

Prints the formula to stdout and exits 0. Standard library only, no
input, no files read — it works from any working directory. Guards
in `main.py` assert all six slots survive into the copy-paste line.

## License

MIT — see [LICENSE](LICENSE).
