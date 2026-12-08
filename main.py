"""Scene-Locked: The Milo Animation Formula.

Writes the final entry text to /output/entry.txt (UTF-8).
Deterministic, offline, standard library only.
"""

import os

ENTRY = """MILO S1-6 verbatim:'small orange tabby,head1.4x body,short legs,amber-green eyes,white muzzle+chest,3 brow stripes,ringed tail white tip,ears up'.Sheet F/S/B+expr ref-all.NEG:recolor/shift/accessories/humans;4legs1tail.
SOUND unbroken:rain no-thunder;hum220Hz+crackle;piano D72BPM 4-bar;no speech,mew S3+S6.rain-18 piano-22 hum-26→-16@S5 mew-14dB;xf1.5s never-mute.
VISUAL:#1B2A4A,#3A5A7C,#FFB347,#FF8C42;key lantern fill cold;35mm16:9 24fps1080p;'soft3D,wet reflections,grain'.NEG:daylight/neon/horror.
BUILD:1 MJv6 seed4217 cref cw100.2 Keyframe img2img.55 seed+n.3 Runway 5s motion4 seed-lock.4 2x→24fps.5 DAW stems@dB.6 QC f1/last vs sheet;stripes≠3/eyes/tip≠sheet→regen seed+1.
PROMPT:[MILO][sheet]+'[act],[shot+mv],lantern[state],rain[level]'+[VISUAL]+NEG;slots only.
S1 WS street enter push-in rain-full.S2 MS puddle hears-hum static amber-faint.S3 CU dead lantern sniff tilt cold.S4 MS shields-lantern track rain-heavy.S5 CU ignites dolly-in rain-eases.S6 WS rests lit pull-back warm."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
