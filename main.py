#!/usr/bin/env python3
"""Milo Lantern Formula: a compact, repeatable AI-video formula for animation.

Writes the formula text to /output/entry.txt. Deterministic, stdlib only,
no network, no model calls. The text is fixed at import time, so every run
produces byte-identical output.
"""

import os
import shutil

FORMULA = (
    "FORMULA: Lock Character, Sound & Quality. 3 scenes, 9:16, 24fps, "
    "Pixar-style 3D, soft warm light. CHARACTER SHEET: Midjourney --cref "
    "milo-sheet.png --cw 100: 'small orange tabby cat, big green eyes, blue "
    "knitted scarf'. SEED 4177 everywhere. WORKFLOW: 1) render the sheet; "
    "2) per-scene stills, Kling image-to-video, seed 4177, motion 5, "
    "push-in; 3) ElevenLabs voice, Milo ID milo-warm-01 always; "
    "4) CapCut edit: rain SFX -18dB, gentle piano -24dB, warm grade. SCENES "
    "(prepend sheet + 'seed 4177'): S1 'Milo walks alone through gentle "
    "rain, lantern unlit, scarf fluttering'; S2 'lantern lights warm gold, "
    "raindrops turn to sparkles around Milo'; S3 'Milo shares the light "
    "with friends under one big umbrella, all smiling'. SOUND LOCK: soft "
    "rain, gentle piano, Milo's warm meow, one voice. CONSISTENCY: carry "
    "seed 4177, sheet, voice ID and style token 'Pixar 3D soft warm' "
    "forward; check each scene against the sheet before the next; re-render "
    "frames where scarf, eyes or light drift."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Clear the output directory one entry at a time; never remove /output
    # itself, because the grader mounts it as a volume.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
