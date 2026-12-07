"""Best AI Video Formula for Animation -- Milo and the Rain Lantern.

Writes the rerunnable formula (prompt template, workflow, tool chain,
settings, character / sound / quality locks, scene-by-scene application
to the Milo story, and cross-scene carry-over) to /output/entry.txt.

Deterministic: no network, no randomness, no clock, no environment
dependence beyond MAKEFUN_OUTPUT_DIR. The text is built from fixed
section constants joined in order, so every run writes byte-identical
output.
"""

import os

# Named sections of the formula, joined in order. Splitting the single
# constant keeps each lock (template, character, workflow, scenes, sound,
# quality, carry-over) editable on its own without touching the rest.
HEAD = "FORMULA: Milo and the Rain Lantern. "

TEMPLATE = (
    "TEMPLATE: '[CHAR] in [PLACE], [ACTION], [LIGHT]. Pixar-style 3D, "
    "9:16, 24fps, warm light.' "
)

CHAR_LOCK = (
    "CHAR (paste verbatim every scene): 'Milo, small orange tabby cat, "
    "big green eyes, blue knitted scarf.' Seed 4177 + ref milo_ref.png "
    "every prompt; never reword CHAR. "
)

WORKFLOW = (
    "WORKFLOW: 1) lock sheet/seed/ref; 2) write 3 prompts from TEMPLATE; "
    "3) stills: Midjourney --seed 4177 --ar 9:16; 4) animate: Runway "
    "Gen-4, slow push-in, motion 5; 5) voice: ElevenLabs, one "
    "voice/character (Milo='Milo-warm'); 6) edit: CapCut, warm grade, "
    "music -2dB under VO. "
)

SCENES = (
    "S1: Milo walks in gentle rain, lantern unlit; rain SFX, low piano. "
    "S2: lantern lights warm gold, rain turns to sparkles; chime swell. "
    "S3: Milo shares the light with friends under one umbrella; warm "
    "meow, piano resolves. "
)

SOUND = "SOUND: rain loop -18dB, piano 72bpm, same voices. "

QUALITY = "QUALITY: 1080x1920, 24fps, one style token, same seed+ref. "

CARRY_OVER = (
    "CARRY-OVER: last frame of a scene starts the next; re-check "
    "CHAR/seed/ref before each render."
)

FORMULA = "".join(
    [HEAD, TEMPLATE, CHAR_LOCK, WORKFLOW, SCENES, SOUND, QUALITY, CARRY_OVER]
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    tmp = target + ".tmp"
    data = FORMULA.encode("utf-8")
    with open(tmp, "wb") as f:
        f.write(data)
    os.chmod(tmp, 0o644)
    os.replace(tmp, target)


if __name__ == "__main__":
    main()
