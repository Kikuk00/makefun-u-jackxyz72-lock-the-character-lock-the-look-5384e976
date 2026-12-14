[![make.fun · u-jackxyz72-lock-the-character-lock-the-look-5384e976](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/Kikuk00/makefun-u-jackxyz72-lock-the-character-lock-the-look-5384e976/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/Kikuk00/makefun-u-jackxyz72-lock-the-character-lock-the-look-5384e976/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)

# Lock the Look: Same Hero Every Shot

```
LOCK THE LOOK: same hero every shot
1 SHEET 2048²: front/¾/profile/back+6 expr.+3 poses, flat light. Anchors verbatim: 'Milo,8,round face,copper bowl-cut,left-cheek mole,teal hoodie #0E7C7B,mustard shorts,red sneakers,4-heads tall,clay-3D'. Swap only [ACTION].
2 SHOT:'[ANCHORS],[ACTION],[CAM 35mm eye-level push-in],[LIGHT warm key+soft fill],[SET blue-tile kitchen],[STYLE clay-3D] --cref sheet.png --cw 100 --seed 4217 --ar 16:9' Neg:'new face/outfit,extra fingers,morphing,text'
3 LOCK: same seed+sheet; LoRA/IP-Adapter 0.8 if supported; wardrobe/props/bg palette frozen; each ≤8s clip starts at prior last frame (img2vid); cut on action.
4 SOUND: clone voice from 30s (ElevenLabs stab.65/sim.85/style.2); VO first ≤14 words/8s, lip-sync to VO (Hedra), -14LUFS; ambience -28dB, music ducked -12dB, SFX on contact only.
5 FINISH: 720p→Topaz 2×, 24→48fps pans only, deflicker, fix hands/eyes; H.264 1080p16Mbps/AAC320k.
FIX drift→raise --cw+shorten; outfit flip→repeat hex; lip-slip→re-time VO.
```

## Why it works

Character drift is rarely one big failure; it is a dozen small freedoms
the model takes when a prompt leaves room. This entry removes those
freedoms in a fixed order. First it builds a single reference sheet
with every angle, expression, and pose under flat light, so identity is
defined once instead of being re-invented per shot. The anchor string
then pins the details models most often mutate — face shape, haircut, a
mole on a specific cheek, garment colours given as a hex value rather
than a vague colour word, and body proportion — and it is pasted
verbatim every time, with only the action slot changing.

The shot line keeps camera, lighting, set, and style in labelled slots
and locks the seed and character-reference weight, which turns each new
clip into a variation on a known frame instead of a fresh casting call.
Continuity is protected mechanically as well: short clips, each one
starting from the previous clip's last frame, with cuts placed on
action so small differences hide inside motion. Sound gets the same
treatment — one cloned voice with fixed stability settings, dialogue
recorded before lip-sync rather than fitted afterwards, and explicit
loudness targets for voice, ambience, music, and effects so episodes
match without re-mixing from scratch. The finishing step is deliberately
conservative: upscale once, interpolate only pans, deflicker, repair
hands and eyes, and export to one named codec profile.

Finally, the closing line is a troubleshooting index rather than
decoration. Each common failure maps to exactly one corrective knob —
raise the reference weight and shorten the clip for drift, repeat the
hex code for an outfit flip, re-time the voiceover for lip slip — so a
bad render leads to a targeted fix instead of a full regeneration —
which is what makes the sheet usable across a whole series, not just
one lucky clip.

## How to run

```sh
python3 main.py
```

The script uses only the Python standard library. It writes the entry
text to `entry.txt` inside the directory named by `MAKEFUN_OUTPUT_DIR`,
falling back to `OUTPUT_DIR`, and then to `/output`. To test locally
without touching `/output`:

```sh
OUTPUT_DIR=/tmp/lock-the-look python3 main.py
cat /tmp/lock-the-look/entry.txt
```
