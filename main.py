from pathlib import Path

TEXT = """RUNI LOCK FORMULA
1 IDENTITY: Runi, 9yo, 3.5-head chibi, crescent scar left cheek, teal bob #0E7C7B+silver front streak, amber eyes, mustard overalls #E3A008/red star patch, brass key necklace; palette +cream #FFF3D6.
2 REF: 6 views front/3-4/side/back/close/full + 5 expr smile/surprise/angry/sad/laugh, attach always.
3 LOCK: seed 4217, ref 0.85, LoRA 0.75, style 0.35; wardrobe/props/bg fixed; match-cut: swinging key.
4 SHOT: '[identity]+[action]+[35mm eye-level slow push]+[warm light]+[soft 3D clay] --neg bad hands, outfit/hair change, blur'
5 VOICE: 9yo bright nasal, pitch +2st, 145wpm, max 12 words/shot, 0.3s pause, lip-sync phonemes; ambience -18LUFS, music-box 72bpm, SFX step=tap, key=ting.
6 FINISH: upscale 2x 1080x1920, interpolate 24fps, deflicker, face 0.4; H.264 12Mbps AAC192k -14LUFS. REJECT: scar/streak/star missing, drift>10%, lips >2f off; regen ref+0.05.
7 FIX: drift>LoRA+0.05; outfit>reattach; flicker>motion0.6+deflicker; voice shift>same clone+seed."""


def main():
    try:
        out = Path("/output")
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(TEXT, encoding="utf-8")
    except OSError:
        out = Path(__file__).resolve().parent / "output"
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(len(TEXT))


if __name__ == "__main__":
    main()
