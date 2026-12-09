#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula entry.

Writes the production formula for AI animation video of Milo the Orange
Cat and the Rain Lantern to /output/entry.txt (gate: 1-1000 chars).
"""

import os

LOCK = (
    "MILO LOCK: orange tabby, round head, big amber eyes, pink nose, "
    "white chest, short tail with dark tip; same proportions, palette "
    "#E8833A/#FFF4E0, 2D flat, thick outline, every scene."
)
SCENES = (
    "S1 Rainy street: Milo under awning, rain streaks, cold blue light, "
    "lantern unlit, static wide shot. "
    "S2 Lantern found: close-up, warm glow grows, hum starts. "
    "S3 Lantern lit: street turns amber, Milo's eyes reflect glow, slow push-in. "
    "S4 Rain stops: lantern hum + soft piano, Milo walks home, tracking shot at eye level."
)
SOUND = (
    "SOUND: rain loop -18dB all scenes, lantern hum 120Hz, piano only S3-4, no voice."
)
TOOL = (
    "TOOL: Veo 3 fast 1080p24, Remotion 1920x1080, seed 7 locked, same "
    "character-sheet image ref every prompt."
)
WORKFLOW = (
    "WORKFLOW: lock sheet > storyboard 4 scenes > gen 3 takes/scene > "
    "pick matching frames > grade teal-amber LUT > mix. "
    "LIGHT: cold blue S1 to warm amber S3-4, one LUT. "
    "CHECK: eyes, nose, tail tip identical each frame."
)

ENTRY = " ".join([LOCK, SCENES, SOUND, TOOL, WORKFLOW])


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
