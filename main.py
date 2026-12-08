"""Scene-Locked: The Milo Animation Formula (make.fun entry).

Writes the formula to /output/entry.txt. The gate accepts 1-1000
characters, so the text is deliberately dense: a verbatim character
lock, a fill-in prompt template, a numeric workflow/toolchain, a
sound lock, and the scene-by-scene application, in that order.
Pure Python stdlib only.
"""

import os

LINES = [
    'LOCK verbatim:"Milo:round orange tabby,cream muzzle/paws,3 forehead '
    "stripes,amber eyes,pink nose,nicked left ear,teal scarf,2.5-head "
    'body,soft 2D storybook,teal-night/amber palette."',
    'TEMPLATE:LOCK+[action]+[lens/move]+[light K]+"same cat,no '
    'redesign/extra limbs/text";neg:morph.',
    "FLOW:1 sheet(front/side/expr)=sole ref.2 stills Flux/Midjourney "
    "--cref sheet --cw100 --ar16:9 seed4242.3 animate ok stills only,"
    "Kling/Runway img2vid 5s/24fps motion3/10,first frame=prev end."
    "4 upscale1080p,teal/amber grade.Reject overlay fails"
    "(stripes/ear/scarf);regen,never edit LOCK.",
    "SOUND:rain loop -18dB all scenes,never restart;lantern hum220Hz "
    "-24dB from S3;piano72bpm D;one chirp-meow clip;no dialogue;12f fades.",
    "SCENES:S1 rainy street wide24mm push-in,under awning,6500K."
    "S2 puddle CU50mm,ripple.S3 alley,finds unlit lantern,hum in."
    "S4 tracking,carrying it,scarf drips.S5 gust,shields flame,diagonal "
    "rain.S6 glow2700K,rain eases,curls beside it,pull-back,hold2s.",
    "QC/cut:stripes/scarf/palette/rain/hum same or regen.",
]
ENTRY = "\n".join(LINES)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    # Read back and enforce the gate: UTF-8 text, 1..1000 characters.
    with open(path, encoding="utf-8") as fh:
        back = fh.read()
    assert back == ENTRY and 1 <= len(back) <= 1000 and back.strip()
    print(f"wrote {path}: {len(back)} chars, read-back OK")


if __name__ == "__main__":
    main()
