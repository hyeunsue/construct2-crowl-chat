"""Assemble series 2 episode 3 (Baekje) (Happy Wan 720p). segments + narration + captions + KO/EN subtitles -> 1080x1920 mp4."""
import os, subprocess, sys

EP = os.path.dirname(os.path.abspath(__file__))
HW, VO, A, OUT = f"{EP}/hw", f"{EP}/vo", f"{EP}/aud", f"{EP}/out"
os.makedirs(OUT, exist_ok=True)

# kind: N = narration over clip, D = dialogue (clip's own lip-synced audio)
# (scene, [(clip, start, end, slow)], duration, kind, voice, voice offset, ambient vol, chunks)
# chunk = (ko, en, start, end) relative to voice start in the ORIGINAL voice file (N; scaled by TEMPO)
#         or to scene start (D / captions)
TEMPO = 1.04   # narration played 4% faster so the Short stays under 3 minutes
OFF, TAIL = 0.2, 0.35


def nd(speech_end, extra=0.0, off=OFF):
    return round(off + speech_end / TEMPO + TAIL + extra, 2)


def N(sid, segs, speech_end, amb, chunks, extra=0.0, off=OFF, v=None):
    return (sid, segs, nd(speech_end, extra, off), "N", f"{VO}/{v or f'N{int(sid):02d}'}.mp3", off, amb, chunks)


SCENES = [
    N("1", [("c01", 0, 10.04, 1.0)], 8.92, 0.55,
      [("같은 산에 오른 두 형제", "Two brothers climbed the same mountain.", 0.0, 1.8),
       ("형은 바다를,\\N동생은 강을 골랐다", "The elder chose the sea; the younger, the river.", 2.3, 5.64),
       ("살아남은 나라는,\\N하나뿐이었다", "Only one kingdom survived.", 6.24, 8.92)]),
    N("2", [("c02", 1.8, 9.04, 1.12)], 8.02, 0.5,
      [("주몽의 두 아들,\\N비류와 온조", "Jumong's two sons, Biryu and Onjo.", 0.0, 2.82),
       ("부여에서 온 이복형 유리가\\N태자가 되자,", "When Yuri, their half-brother from Buyeo, became crown prince,", 3.54, 6.28),
       ("형제는 두려워졌다", "the brothers grew afraid.", 6.28, 8.02)]),
    ("3", [("c03", 0, 7.04, 1.0)], 6.2, "D", None, 0, 1.0,
     [("여기 있으면, 태자가\\N우리를 그냥 두지 않을 것이다", "If we stay, the crown prince will not leave us be.", 0.3, 3.58),
      ("남쪽으로 가자", "Let's go south.", 3.6, 5.7)]),
    N("4", [("c04", 0, 8.04, 1.0)], 6.98, 0.5,
      [("형제는 오간, 마려 등\\N열 신하와 함께 남쪽으로 떠났다", "With ten retainers, Ogan and Maryeo among them, the brothers went south.", 0.0, 5.12),
       ("따르는 백성이 많았다", "Many people followed them.", 5.12, 6.98)]),
    N("5", [("c05", 0, 6.04, 1.0)], 4.88, 0.55,
      [("한산에 이르자,\\N형제는 부아악에 올라", "Reaching Hansan, the brothers climbed Mount Bua", 0.0, 2.88),
       ("살 만한 땅을 내려다보았다", "and looked down for land to settle.", 2.88, 4.88)]),
    ("6", [("c06", 0, 5.04, 1.0)], 4.4, "D", None, 0, 1.0,
     [("나는 저 바닷가에 살겠다", "I will live by that sea.", 0.4, 4.0)]),
    ("7", [("c07", 0, 15.04, 1.0)], 13.5, "D", None, 0, 1.0,
     [("이 하남 땅은 북으로 한수를 두르고,\\N동으로 높은 산에 기대며,", "This land south of the river has the Han to the north and high mountains behind it to the east;", 0.3, 5.44),
      ("남으로 기름진 들을 바라보고,\\N서로는 큰 바다가 막고 있습니다", "it looks over fertile fields to the south, and the great sea guards it to the west.", 5.44, 9.9),
      ("여기에 도읍하심이 마땅합니다", "It is fitting to make your capital here.", 10.6, 13.2)]),
    N("8", [("c08", 0, 6.04, 1.0)], 5.12, 0.5,
      [("비류는 듣지 않았다", "Biryu would not listen.", 0.0, 1.54),
       ("백성을 나누어,\\N바닷가 미추홀로 떠났다", "He split the people and left for Michuhol by the sea.", 1.72, 5.12)]),
    N("9", [("c09", 0, 9.04, 1.0)], 7.42, 0.5,
      [("온조는 하남 위례성에 도읍하고,", "Onjo made his capital at Wiryeseong, south of the river,", 0.0, 2.36),
       ("열 신하를 보좌로 삼아\\N나라를 세웠다", "and with the ten retainers as his aides, founded a kingdom.", 2.88, 5.52),
       ("이름은 십제", "He named it Sipje.", 5.82, 7.42)]),
    N("10", [("c10", 0, 4.2, 1.0), ("c10b", 0, 4.6, 1.0)], 8.28, 0.55,
      [("그러나 미추홀은\\N땅이 질고 물이 짰다", "But at Michuhol the ground was wet and the water salty.", 0.0, 3.4),
       ("위례에 와 보니, 도읍은 자리를 잡았고\\N백성은 평안했다", "At Wirye, he saw the capital settled and the people at peace.", 4.18, 8.28)]),
    N("11", [("c11", 0, 4.8, 1.0), ("c11b", 0, 5.04, 1.0)], 9.22, 0.5,
      [("비류는 부끄러워하고\\N뉘우치다 세상을 떠났다", "Biryu died in shame and regret.", 0.0, 4.38),
       ("그의 백성은 모두 위례로 왔고,", "All his people came to Wirye,", 4.7, 7.12),
       ("나라 이름은 백제가 되었다", "and the kingdom's name became Baekje.", 7.12, 9.22)]),
    N("12", [("c12", 0, 8.04, 1.0)], 6.68, 0.6,
      [("왕이 된 지 8년째 봄,", "In the spring of his 8th year,", 0.0, 1.7),
       ("말갈 군사 3천이\\N위례성을 에워쌌다", "3,000 Malgal troops surrounded Wiryeseong.", 1.7, 4.0),
       ("온조는 성문을 닫고\\N나가지 않았다", "Onjo shut the gates and did not go out.", 4.6, 6.68)]),
    ("13", [("c13", 0, 7.04, 1.0)], 6.2, "D", None, 0, 1.0,
     [("열흘 만에\\N적의 군량이 떨어졌다!", "In ten days the enemy's food has run out!", 0.3, 2.98),
      ("날랜 군사를 골라라!\\N뒤쫓는다!", "Pick the swiftest men! We pursue!", 3.04, 5.7)]),
    N("14", [("c14", 0, 6.5, 1.0), ("c14b", 1.5, 6.04, 1.0)], 6.18, 0.75,
      [("온조는 대부현까지 쫓아가,", "Onjo chased them to Daebuhyeon", 0.0, 1.64),
       ("단 한 번 싸움으로 이겼다", "and won in a single battle.", 1.64, 3.42),
       ("죽이거나 사로잡은 적이\\N5백여 명이었다", "Over 500 of the enemy were killed or captured.", 3.42, 6.18)], extra=2.3, off=1.8),
    ("15", [("c15", 0, 9.04, 1.0)], 9.0, "D", None, 0, 1.0,
     [("왕이 처음 강을 건너왔을 때,\\N발 디딜 곳도 없었소", "When you first crossed the river, you had nowhere to set your foot.", 0.3, 3.4),
      ("우리가 동북쪽 백 리 땅을\\N떼어 주었거늘,", "We gave you a hundred li of land in the northeast,", 3.8, 6.64),
      ("이제 성을 쌓아\\N우리 땅을 넘보는 것이오?", "and now you build walls and covet our land?", 6.64, 8.95)]),
    ("16", [("c16", 0, 8.04, 1.0)], 8.0, "D", None, 0, 1.0,
     [("마한은 갈수록 약해지고 있다", "Mahan grows weaker by the day.", 0.2, 1.95),
      ("남이 먼저 차지하면\\N후회해도 늦다", "If another takes it first, regret will come too late.", 2.1, 6.02),
      ("우리가 먼저 취한다", "We take it first.", 6.02, 7.95)]),
    N("17", [("c17", 0, 4.6, 1.0), ("c17b", 0, 5.5, 1.0)], 9.12, 0.65,
      [("그해 겨울, 온조는 사냥을 간다며\\N군사를 이끌고 나가,", "That winter, claiming to go hunting, Onjo led out his army", 0.0, 4.16),
       ("마한을 기습했다", "and struck Mahan by surprise.", 4.16, 5.76),
       ("마한의 고을들이\\N차례로 무너졌다", "Mahan's towns fell one after another.", 6.34, 9.12)], extra=0.4, v="N17r"),
    N("18", [("c18", 0, 9.6, 1.0)], 9.52, 0.5,
      [("원산과 금현, 두 성만이 버티다가\\N이듬해 여름 항복했다", "Only two forts, Wonsan and Geumhyeon, held out, and surrendered the next summer.", 0.0, 4.82),
       ("『삼국사기』는 적었다.\\N마한은 마침내 망했다", "The Samguk Sagi records it: Mahan finally fell.", 5.52, 9.52)], v="N18r"),
    N("19", [("c19", 0, 9.04, 1.0)], 7.52, 0.55,
      [("형은 바다를 골랐고,\\N동생은 강을 골랐다", "The elder chose the sea; the younger chose the river.", 0.0, 3.4),
       ("그 강가에서 시작된 나라가,\\N백제였다", "The kingdom born on that riverbank was Baekje.", 3.68, 7.52)], extra=0.6),
]
CAPS = [
    ("2", "비류 · 주몽의 아들, 온조의 형\\N온조 · 훗날 백제를 세운 왕", "Biryu, Jumong's son and Onjo's elder brother · Onjo, later founder of Baekje", 0.4, 3.9),
    ("3", "대사는 원문 각색", "Line adapted from the record", 0.2, 3.0),
    ("5", "부아악\\N(지금의 북한산으로 추정)", "Mount Bua (thought to be today's Bukhansan)", 0.3, 3.9),
    ("7", "온조를 따른 열 신하", "The ten retainers who followed Onjo", 0.3, 3.8),
    ("8", "미추홀\\N(지금의 인천으로 추정)", "Michuhol (thought to be today's Incheon)", 1.9, 5.3),
    ("9", "십제 건국 · 기원전 18년\\N(『삼국사기』)", "Sipje founded, 18 BC (Samguk Sagi)", 3.0, 7.5),
    ("11", "십제 → 백제\\N백성이 즐거이 따라왔다 하여", "Sipje became Baekje, because the people had gladly followed", 5.0, 9.3),
    ("12", "말갈 · 북쪽의 이웃 부족", "Malgal, a neighbouring people to the north", 1.7, 4.9),
    ("14", "대부현 전투", "Battle of Daebuhyeon", 0.3, 3.2),
    ("15", "마한 왕의 사신 · 온조왕 24년", "Envoy of the Mahan king · Onjo's 24th year", 0.3, 3.6),
    ("16", "2년 뒤 · 온조왕 26년", "Two years later · Onjo's 26th year", 0.3, 3.2),
    ("17", "마한 기습 · 온조왕 26년 겨울", "Raid on Mahan · winter of Onjo's 26th year", 0.3, 3.6),
    ("18", "『삼국사기』 기록 · 학계는 마한이\\N더 늦게까지 남았다고 본다", "So says the Samguk Sagi; historians think Mahan lasted longer", 5.4, 9.6),
]
END_CARD = ("삼국은 어떻게 시작됐나\\N· 3편 백제 (완결) ·", "Part 3: Baekje (final)")
TITLE = "삼국은 어떻게 시작됐나 · 3편"
TITLE_END = 5.0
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
            fl.append(f"[{vi}:a]atempo={TEMPO},aresample=48000,asetpts=N/SR/TB,adelay={int(off*1000)}|{int(off*1000)},loudnorm=I=-16:TP=-2,aresample=48000,asetpts=N/SR/TB,apad,atrim=duration={d}[vo]")
            fl.append("[amb][vo]amix=inputs=2:normalize=0,aformat=channel_layouts=stereo[a]")
        else:
            fl.append(f"[ca]volume={amb},loudnorm=I=-16.5:TP=-2,apad,atrim=duration={d},aformat=channel_layouts=stereo[a]")
        run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(fl), "-map", "[v]", "-map", "[a]",
             "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", p])
    parts.append(p)
    base = t0 + (off if kind == "N" else 0)
    sc = 1 / TEMPO if kind == "N" else 1.0
    for k, e, cs, ce in chunks:
        events.append((base + cs * sc, min(base + ce * sc, t0 + d - 0.02), k, e, False))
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
final = f"{OUT}/삼국_3편_백제_최종.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", f"{OUT}/joined.mp4",
     "-vf", f"ass={OUT}/subs.ass", "-af", f"volume={gain:.2f}dB,alimiter=limit=0.79:attack=1:release=60:level=disabled",
     "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
     "-c:a", "aac", "-b:a", "192k", "-ar", "48000", final])
print(f"done {final} length {dur(final):.2f}s (scenes {t0:.1f}s + end {END_EXTRA}s)")
