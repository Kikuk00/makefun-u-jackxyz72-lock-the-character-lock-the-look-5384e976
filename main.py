"""Emit a compact character-consistency recipe for AI video shots.

The program is deliberately tiny: it holds one finished prompt sheet,
checks that the sheet still fits the bounty length gate, and writes it
to the grader's output directory.  Nothing is fetched, randomised, or
derived at runtime, so every run produces byte-identical text.
"""

import os

TEXT = """LOCK THE LOOK: same hero every shot
1 SHEET 2048²: front/¾/profile/back+6 expr.+3 poses, flat light. Anchors verbatim: 'Milo,8,round face,copper bowl-cut,left-cheek mole,teal hoodie #0E7C7B,mustard shorts,red sneakers,4-heads tall,clay-3D'. Swap only [ACTION].
2 SHOT:'[ANCHORS],[ACTION],[CAM 35mm eye-level push-in],[LIGHT warm key+soft fill],[SET blue-tile kitchen],[STYLE clay-3D] --cref sheet.png --cw 100 --seed 4217 --ar 16:9' Neg:'new face/outfit,extra fingers,morphing,text'
3 LOCK: same seed+sheet; LoRA/IP-Adapter 0.8 if supported; wardrobe/props/bg palette frozen; each ≤8s clip starts at prior last frame (img2vid); cut on action.
4 SOUND: clone voice from 30s (ElevenLabs stab.65/sim.85/style.2); VO first ≤14 words/8s, lip-sync to VO (Hedra), -14LUFS; ambience -28dB, music ducked -12dB, SFX on contact only.
5 FINISH: 720p→Topaz 2×, 24→48fps pans only, deflicker, fix hands/eyes; H.264 1080p16Mbps/AAC320k.
FIX drift→raise --cw+shorten; outfit flip→repeat hex; lip-slip→re-time VO."""


def main() -> None:
    # Gate first: fail loudly rather than emit an over-length entry.
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    assert "\n" in TEXT
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
