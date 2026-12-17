"""Assemble series 2 episode 1 (Silla) (Happy Wan 720p). segments + narration + captions + KO/EN subtitles -> 1080x1920 mp4."""
import os, subprocess, sys

EP = os.path.dirname(os.path.abspath(__file__))
HW, VO, A, OUT = f"{EP}/hw", f"{EP}/vo", f"{EP}/aud", f"{EP}/out"
os.makedirs(OUT, exist_ok=True)

# kind: N = narration over clip, D = dialogue (clip's own lip-synced audio)
# (scene, [(clip, start, end, slow)], duration, kind, voice, voice offset, ambient vol, chunks)
# chunk = (ko, en, start, end[, caption]) relative to voice start (N) or scene start (D/caption)
D11_END = 9.0
D11_CHUNKS = [("이곳 백성은\\N서로 훔치지 않습니다", "The people here do not steal from one another.", 0.05, 3.4),
              ("이런 나라를 몰래 치는 건…\\N도둑질과 다를 게 없습니다", "To attack such a land in secret is no better than theft.", 3.8, 8.9)]
SCENES = [
    ("1", [("c01", 0, 6.04, 1.0)], 6.0, "N", f"{VO}/N01.mp3", 0.3, 0.6,
     [("고조선이 무너진 뒤…", "After Gojoseon fell...", 0.0, 1.4),
      ("살아남은 사람들은,\\N어디로 갔을까?", "where did the survivors go?", 1.4, 5.0)]),
    ("2", [("c02", 0, 8.04, 1.02)], 8.2, "N", f"{VO}/N02.mp3", 0.3, 0.5,
     [("『삼국사기』는\\N이렇게 적었다", "The Samguk Sagi records:", 0.0, 2.2),
      ("고조선의 유민들이\\N산골짜기에 흩어져", "Gojoseon's refugees scattered into the mountain valleys", 2.6, 5.56),
      ("여섯 마을을\\N이루었다고", "and formed six villages.", 5.56, 7.7)]),
    ("3", [("c03", 0, 6.04, 1.0)], 6.0, "N", f"{VO}/N03.mp3", 0.3, 0.5,
     [("이 여섯 마을이,", "These six villages", 0.0, 1.1),
      ("남쪽 삼한 가운데 하나인\\N진한의 여섯 부였다", "were the six clans of Jinhan, one of the Three Han of the south.", 1.1, 5.3)]),
    ("4", [("c04", 0, 10.04, 1.0)], 10.0, "N", f"{VO}/N04b.mp3", 0.3, 0.6,
     [("기록에 따르면,", "According to the record,", 0.0, 0.8),
      ("고허촌 촌장 소벌공은\\N숲에서 이상한 것을 보았다", "Sobeolgong, chief of Goheo village, saw something strange in the forest.", 0.8, 5.25),
      ("말 한 마리가,\\N무릎을 꿇고 울고 있었다", "A horse was kneeling and crying out.", 5.35, 9.5)]),
    ("5", [("c05", 0, 9.04, 1.0)], 9.0, "N", f"{VO}/N05.mp3", 0.3, 0.5,
     [("다가가 보니\\N말은 사라지고,", "When he came closer, the horse was gone,", 0.0, 1.84),
      ("커다란 알 하나만\\N남아 있었다", "and only a huge egg remained.", 1.84, 4.8),
      ("알을 가르자…\\N아기가 나왔다", "He split it open... and a baby came out.", 5.1, 8.3)]),
    ("6", [("c06", 0, 7.04, 1.06)], 7.4, "N", f"{VO}/N06.mp3", 0.3, 0.5,
     [("아이는 열 살 남짓에\\N이미 남달랐고,", "By about ten, the boy was already remarkable,", 0.0, 2.58),
      ("여섯 마을 사람들은\\N그를 받들어 왕으로 세웠다", "and the six villages raised him up as their king.", 2.58, 6.9)]),
    ("7", [("c07", 0, 6.04, 1.08)], 6.5, "N", f"{VO}/N07.mp3", 0.3, 0.5,
     [("그때 나이 열세 살", "He was thirteen.", 0.0, 1.85),
      ("이름은 박혁거세", "His name: Bak Hyeokgeose.", 1.95, 3.5),
      ("나라 이름은\\N서나벌이었다", "His country: Seonabeol.", 3.7, 6.0)]),
    ("8", [("c08", 0, 5.04, 1.0)], 5.0, "N", f"{VO}/N08.mp3", 0.3, 0.5,
     [("알이 박처럼 생겼다 하여,", "Because the egg looked like a gourd (bak),", 0.0, 1.8),
      ("성을 박이라 했다", "his family name became Bak.", 1.8, 4.4)]),
    ("9", [("c09", 0, 6.04, 1.11)], 6.7, "N", f"{VO}/N09c.mp3", 0.3, 0.6,
     [("왕이 된 지\\N30년째 되던 해", "In the 30th year of his reign,", 0.0, 2.36),
      ("낙랑 사람들이\\N군사를 이끌고 쳐들어왔다", "the people of Lelang came to attack with troops.", 2.36, 6.1)]),
    ("10", [("c10", 0, 9.04, 1.0)], 9.0, "N", f"{VO}/N10.mp3", 0.3, 0.5,
     [("그런데 그들이 본 것은…", "But what they saw...", 0.0, 1.78),
      ("밤에도 문을 잠그지 않은 집들,", "were houses left unlocked at night,", 1.78, 5.0),
      ("들판에 그대로\\N쌓아 둔 곡식이었다", "and grain piled openly in the fields.", 5.3, 8.5)]),
    ("11", [("c11", 0, D11_END, 1.0)], D11_END, "D", None, 0, 1.0, D11_CHUNKS),
    ("12", [("c12", 0, 5.04, 1.0)], 5.0, "N", f"{VO}/N12.mp3", 0.3, 0.6,
     [("그들은 그대로,\\N군사를 돌렸다", "And so they turned back.", 0.0, 3.2)]),
    ("13", [("c13", 0, 9.04, 1.0)], 9.0, "N", f"{VO}/N13c.mp3", 0.3, 0.5,
     [("고조선 유민들의 여섯 마을에서\\N시작된 이 나라는,", "Born from the six villages of Gojoseon's refugees, this kingdom", 0.0, 3.24),
      ("천 년 가까이 이어진다", "would last nearly a thousand years.", 3.24, 5.6),
      ("훗날의 이름… 신라", "Its later name... Silla.", 5.8, 8.6)]),
    ("14", [("c14", 0, 3.7, 1.33), ("c14", 5.2, 10.04, 1.33)], 11.3, "N", f"{VO}/N14c.mp3", 0.3, 0.5,
     [("한편, 신라가 세워지고\\N20년쯤 뒤", "Meanwhile, about twenty years after Silla was founded,", 0.0, 3.06),
      ("북쪽 부여에서는 한 사내가\\N목숨을 걸고 달아나고 있었다", "in Buyeo to the north, a man was running for his life.", 3.06, 8.0),
      ("다음 이야기, 고구려", "Next: Goguryeo.", 8.26, 10.8)]),
]
CAPS = [
    ("2", "『삼국사기』 신라본기", "Samguk Sagi, Annals of Silla", 0.3, 2.5),
    ("3", "진한 6부\\N(진한은 삼한의 하나)", "Six clans of Jinhan (Jinhan was one of the Three Han)", 1.4, 5.8),
    ("4", "소벌공 · 고허촌 촌장", "Sobeolgong, chief of Goheo village", 1.1, 5.4),
    ("7", "박혁거세 · 기원전 57년 즉위\\N(『삼국사기』)", "Bak Hyeokgeose, crowned 57 BC (Samguk Sagi)", 2.2, 6.3),
    ("9", "낙랑 · 고조선 땅에\\N한나라가 둔 군", "Lelang, a Han commandery on former Gojoseon land", 2.4, 5.9),
    ("11", "낙랑 장수 · 대사는 원문 각색", "Lelang commander (line adapted from the record)", 0.2, 3.4),
    ("13", "신라 · 기원전 57년 ~ 935년", "Silla, 57 BC to AD 935", 6.1, 8.9),
]
END_CARD = ("삼국은 어떻게 시작됐나\\N· 1편 신라 ·", "Part 1: Silla")
TITLE = "삼국은 어떻게 시작됐나 · 1편"
TITLE_END = 5.4
END_EXTRA = 2.5
ONLY = set(sys.argv[1:])  # optional: build only these scenes' parts (for checks)


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"FAILED: {' '.join(cmd)}\n{r.stderr[-2000:]}")
    return r


def dur(path):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]).stdout)


def ts(t):
    h, m = int(t // 3600), int(t % 3600 // 60)
    return f"{h}:{m:02d}:{t % 60:05.2f}"


UP = "scale=1080:1920:flags=lanczos,cas=0.45,fps=30,format=yuv420p"
parts, t0, events, starts = [], 0.0, [], {}
for sid, segs, d, kind, voice, off, amb, chunks in SCENES:
    starts[sid] = t0
    p = f"{OUT}/p{sid}.mp4"
    if (not ONLY or sid in ONLY) and not os.environ.get("SKIP"):
        ins, fl, vl, al = [], [], "", ""
        for i, (clip, ss, to, slow) in enumerate(segs):
            ins += ["-i", f"{HW}/{clip}.mp4"]
            fl.append(f"[{i}:v]trim={ss}:{to},setpts=(PTS-STARTPTS)*{slow},{UP}[v{i}]")
            fl.append(f"[{i}:a]atrim={ss}:{to},asetpts=PTS-STARTPTS,atempo={1/slow:.4f}[a{i}]")
            vl += f"[v{i}]"; al += f"[a{i}]"
        n = len(segs)
        fl.append(f"{vl}concat=n={n}:v=1:a=0,tpad=stop_mode=clone:stop_duration=2,trim=duration={d},setpts=PTS-STARTPTS[v]")
        fl.append(f"{al}concat=n={n}:v=0:a=1,aresample=48000[ca]")
        if kind == "N":
            ins += ["-i", voice]
            vi = n
            fl.append(f"[ca]volume={amb},apad,atrim=duration={d}[amb]")
            fl.append(f"[{vi}:a]aresample=48000,adelay={int(off*1000)}|{int(off*1000)},loudnorm=I=-16:TP=-2,apad,atrim=duration={d}[vo]")
            fl.append("[amb][vo]amix=inputs=2:normalize=0,aformat=channel_layouts=stereo[a]")
        else:
            fl.append(f"[ca]volume={amb},loudnorm=I=-16.5:TP=-2,apad,atrim=duration={d},aformat=channel_layouts=stereo[a]")
        run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(fl), "-map", "[v]", "-map", "[a]",
             "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", p])
    parts.append(p)
    base = t0 + (off if kind == "N" else 0)
    for k, e, cs, ce in chunks:
        events.append((base + cs, min(base + ce, t0 + d - 0.02), k, e, False))
    t0 += d
for sid, k, e, cs, ce in CAPS:
    events.append((starts[sid] + cs, starts[sid] + ce, k, e, True))

if ONLY:
    sys.exit(f"built parts {sorted(ONLY)}")

endp = f"{OUT}/pend.mp4"
run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=black:s=1080x1920:r=30:d={END_EXTRA}",
     "-i", f"{A}/drum.wav", "-filter_complex", f"[1:a]volume=0.8,apad,atrim=duration={END_EXTRA},aresample=48000,aformat=channel_layouts=stereo[a]",
     "-map", "0:v", "-map", "[a]", "-t", str(END_EXTRA), "-pix_fmt", "yuv420p", "-c:v", "libx264", "-crf", "18", "-c:a", "aac", "-b:a", "192k", endp])
parts.append(endp)

ass = [
    "[Script Info]", "ScriptType: v4.00+", "PlayResX: 1080", "PlayResY: 1920", "WrapStyle: 0", "",
    "[V4+ Styles]",
    "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, "
    "Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
    "Style: Sub,NanumSquare,64,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,4.5,1.5,2,60,180,400,1",
    "Style: Cap,NanumMyeongjo,54,&H0080D8F0,&H00FFFFFF,&H00000000,&H96000000,1,0,0,0,100,100,1,0,1,6,2.5,8,60,180,330,1",
    "Style: Title,NanumMyeongjo,46,&H00E6F0FF,&H00FFFFFF,&H00000000,&H64000000,1,0,0,0,100,100,1,0,1,3,1,8,60,180,250,1",
    "Style: End,NanumMyeongjo,76,&H00E6F0FF,&H00FFFFFF,&H00000000,&H64000000,1,0,0,0,100,100,2,0,1,3,1,5,60,60,0,1",
    "",
    "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
    f"Dialogue: 0,{ts(0)},{ts(TITLE_END)},Title,,0,0,0,,{{\\fad(300,800)}}{TITLE}",
    f"Dialogue: 0,{ts(t0)},{ts(t0 + END_EXTRA)},End,,0,0,0,,{{\\fad(300,300)}}{END_CARD[0]}",
]
for s, e, k, en, cap in events:
    style = "Cap" if cap else "Sub"
    fs = 36 if cap else 42
    ass.append(f"Dialogue: 1,{ts(s)},{ts(e)},{style},,0,0,0,,{{\\fad(200,250)}}{k}\\N{{\\fs{fs}\\c&H9CF0FF&\\bord3\\b0}}{en}")
open(f"{OUT}/subs.ass", "w", encoding="utf-8").write("\n".join(ass) + "\n")

lst = f"{OUT}/list.txt"
open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", f"{OUT}/joined.mp4"])
# static gain to -14 LUFS (one-pass loudnorm overshot at the start)
import re
m = run(["ffmpeg", "-nostats", "-i", f"{OUT}/joined.mp4", "-vn", "-af", "ebur128", "-f", "null", "-"]).stderr
gain = -14.0 - float(re.findall(r"I:\s+(-?[\d.]+) LUFS", m)[-1])
final = f"{OUT}/삼국_1편_신라_최종.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", f"{OUT}/joined.mp4",
     "-vf", f"ass={OUT}/subs.ass", "-af", f"volume={gain:.2f}dB,alimiter=limit=0.79:attack=1:release=60:level=disabled",
     "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
     "-c:a", "aac", "-b:a", "192k", "-ar", "48000", final])
print(f"done {final} length {dur(final):.2f}s (scenes {t0:.1f}s + end {END_EXTRA}s)")
