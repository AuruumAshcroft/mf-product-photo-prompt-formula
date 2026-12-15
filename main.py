"""The Product Photo Prompt Formula — make.fun entry.

Writes one reusable fill-in AI image prompt template plus one filled
example to /output/entry.txt. Only two slots change per product:
[PRODUCT] and [COLOR/MATERIAL]; every photographic decision
(lighting, background, angle, lens, style) is locked in the template.
"""

import os

ENTRY = (
    'Template (swap two slots): "Studio photo of one [PRODUCT] in '
    "[COLOR/MATERIAL], centered, square crop, three-quarter front view "
    "at eye level, 85mm lens, f/8, sharp focus, large softbox upper-left "
    "at 45\u00b0, white reflector right, seamless matte warm-white "
    "background and surface, soft shadow beneath, minimalist e-commerce "
    "style, true color; no hands, props, text, logos, "
    'clutter."\n'
    'Example: "Studio photo of one ceramic mug in matte sage green, '
    "empty, handle right, centered, square crop, three-quarter front "
    "view at eye level, 85mm lens, f/8, sharp focus, large softbox "
    "upper-left at 45\u00b0, white reflector right, seamless matte "
    "warm-white background and surface, soft shadow beneath, minimalist "
    "e-commerce style, true color; no hands, props, "
    'text, logos, clutter."'
)

MAX_CHARS = 780
MAX_WORDS = 120
OUTPUT_PATH = "/output/entry.txt"


def validate(entry):
    """Fail fast if the entry breaks the bounty gate or the formula."""
    if not entry or not entry.strip():
        raise ValueError("entry is empty")
    if len(entry.encode("utf-8")) > MAX_CHARS:
        raise ValueError(
            "entry is %d UTF-8 chars, limit is %d"
            % (len(entry.encode("utf-8")), MAX_CHARS)
        )
    words = entry.split()
    if len(words) > MAX_WORDS:
        raise ValueError(
            "entry is %d words, limit is %d" % (len(words), MAX_WORDS)
        )
    if "Template" not in entry:
        raise ValueError("template marker missing")
    if "Example:" not in entry:
        raise ValueError("example marker missing")
    template, example = entry.split("Example:", 1)
    for slot in ("[PRODUCT]", "[COLOR/MATERIAL]"):
        if template.count(slot) != 1:
            raise ValueError(
                "template must contain exactly one %s slot" % slot
            )
    if template.count("[") != 2 or template.count("]") != 2:
        raise ValueError("template must contain exactly two bracket slots")
    if "[" in example or "]" in example:
        raise ValueError("example must be fully filled: no bracket slots")
    # Every photographic decision must stay locked in the text.
    for locked in (
        "softbox",        # lighting
        "reflector",      # lighting fill
        "background",     # background
        "three-quarter",  # camera angle
        "85mm",           # lens
        "style",          # style
    ):
        if locked not in entry:
            raise ValueError("locked decision missing: %s" % locked)
    return entry


def main():
    entry = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(entry)
    print("wrote %s" % OUTPUT_PATH)
    print(
        "chars=%d utf8_bytes=%d words=%d"
        % (len(entry), len(entry.encode("utf-8")), len(entry.split()))
    )
    print(entry)


if __name__ == "__main__":
    main()
