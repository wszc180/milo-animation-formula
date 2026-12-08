"""Milo Animation Formula — scene-locked prompt formula entry.

Writes the formula to /output/entry.txt (OUTPUT_DIR env override for
local runs). The gate requires UTF-8 text of 1..1000 chars, not only
whitespace; the formula below is 998 chars.
"""
import os
from pathlib import Path

FORMULA = 'MILO FORMULA — Scene-Locked Animation\nCHARACTER LOCK (paste verbatim every scene): "Milo, small orange tabby, round face, amber eyes, cream belly, red scarf, head:body 1:1.2, cel-shaded, soft outline." Never reword.\nPROMPT TEMPLATE: [LOCK] + Scene: <action> + Place: <set> + Light: <light> + Camera: <move> + Sound: <cue> + Style: warm amber palette, 24fps, 16:9.\nSCENES: 1 Rainy street: Milo under awning, drizzle, neon reflections, wide shot, rain patter + low strings. 2 Alley: Milo follows a glowing lantern, tracking shot, footsteps, hum rises. 3 Rooftop: lantern lights, close-up amber eyes, hum swells, strings lift. 4 Glow: lantern opens, Milo bathed in light, crane up, hum + choir pad.\nWORKFLOW: seed 7 fixed; 4 takes/scene, keep best; img2img 0.35 for continuity; upscale 2x, denoise 0.2.\nTOOLS: Runway Gen-4 (motion 5, camera locked) / Pika 2.2; DaVinci edit; audio: rain loop -18dB, hum 220Hz sine -24dB, strings -14dB; master -16 LUFS.\nQC: frame-match LOCK at every cut; reject drift.'

def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = FORMULA
    assert text == text.strip(), "no leading/trailing whitespace"
    assert 1 <= len(text) <= 1000, f"length {len(text)} outside gate 1..1000"
    text.encode("utf-8")
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    # Post-write verification: read back and confirm byte-identical output.
    roundtrip = (out_dir / "entry.txt").read_text(encoding="utf-8")
    assert roundtrip == text, "entry.txt differs from FORMULA after write"
    print(f"wrote {len(text)} chars / {len(text.encode('utf-8'))} bytes to {out_dir / 'entry.txt'}")

if __name__ == "__main__":
    main()
