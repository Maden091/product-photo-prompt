#!/usr/bin/env python3
"""The product-photo prompt formula: six slots, one copy-paste line.

Most weak product prompts fail the same way: adjectives where decisions
should be ("beautiful, high quality, professional"). Image models do
not need praise, they need placement. This formula forces six concrete
decisions in a fixed order -- product, surface, light, camera, layout,
exclusions -- then shows the same line filled in for a real product so
the slots are obvious. Swap the brackets, keep the order, delete
nothing: the exclusion slot is what stops invented logos and warped
labels, and it only works when it comes last.
"""

SLOTS = [
    ("PRODUCT", "material + finish + colour + the one detail that sells it"),
    ("SURFACE", "what it sits on and what is behind it, named, not 'nice'"),
    ("LIGHT", "direction + quality + where the shadow falls"),
    ("CAMERA", "angle + distance + what must stay sharp"),
    ("LAYOUT", "aspect ratio + where the empty space goes"),
    ("NEVER", "text, logos, hands, extra products -- listed, not implied"),
]

TEMPLATE = (
    "[PRODUCT] on [SURFACE], [LIGHT], [CAMERA], [LAYOUT]. "
    "Never: [NEVER]."
)

EXAMPLE = (
    "Frosted amber glass serum bottle, matte black dropper cap, "
    "label facing camera, on a wet slate slab against a deep green "
    "backdrop, soft window light from the left with one long shadow "
    "to the right, eye-level close shot, label tack-sharp, vertical "
    "4:5 with empty space above the cap for a headline. "
    "Never: invented text, logos, hands, extra bottles, reflections "
    "that hide the label."
)

FIXES = [
    ("Label warped or misspelled",
     "add 'keep the label exactly as in the reference photo' and "
     "shorten every other slot -- the model spends attention where "
     "you spend words."),
    ("Product looks pasted on",
     "name the contact shadow in LIGHT ('soft shadow pooling under "
     "the base'); floating products are a lighting omission."),
    ("Scene steals the shot",
     "cut SURFACE to one material and one colour; props earn their "
     "place only if they explain size or use."),
]


def render() -> str:
    # Revision guard: the formula is six slots or it is not the formula;
    # fail loudly if an edit ever drops one instead of printing a stub.
    assert len(SLOTS) == 6, "formula must keep exactly six slots"
    assert all(f"[{name}]" in TEMPLATE for name, _ in SLOTS), \
        "every slot must appear in the copy-paste line"
    lines = ["THE PRODUCT-PHOTO PROMPT FORMULA", ""]
    for i, (name, hint) in enumerate(SLOTS, 1):
        lines.append(f"{i}. {name:<8} {hint}")
    lines += ["", "Copy-paste line:", f"  {TEMPLATE}", "",
              "Filled in (serum bottle):", f"  {EXAMPLE}", "",
              "When it breaks:"]
    for problem, fix in FIXES:
        lines.append(f"  - {problem}: {fix}")
    return "\n".join(lines)


def main() -> None:
    print(render())


if __name__ == "__main__":
    main()
