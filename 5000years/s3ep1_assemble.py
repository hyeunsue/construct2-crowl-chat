"""Assemble series 3 episode 1 (King Gogukwon) (Happy Wan 720p). segments + narration + captions + KO/EN subtitles -> 1080x1920 mp4."""
import os, subprocess, sys

EP = os.environ.get("EP", os.path.dirname(os.path.abspath(__file__)))
HW, VO, A, OUT = f"{EP}/hw", f"{EP}/vo", f"{EP}/aud", f"{EP}/out"
os.makedirs(OUT, exist_ok=True)

# kind: N = narration over clip, D = dialogue (clip's own lip-synced audio)
# (scene, [(clip, start, end, slow)], duration, kind, voice, voice offset, ambient vol, chunks)
# chunk = (ko, en, start, end) relative to voice start in the ORIGINAL voice file (N; scaled by TEMPO)
#         or to scene start (D / captions)
TEMPO = 1.06   # narration played 6% faster so the Short stays under 3 minutes
OFF, TAIL = 0.15, 0.25


def N(sid, segs, speech_end, amb, chunks, extra=0.0, off=OFF):
    d = round(off + speech_end / TEMPO + TAIL + extra, 2)
    return (sid, segs, d, "N", f"{VO}/N{int(sid):02d}.mp3", off, amb, chunks)


SCENES = [
    N("1", [("c01", 0.3, 7.04, 1.0)], 6.32, 0.6,
      [("화살 하나가\\N고구려 왕을 쓰러뜨렸다", "A single arrow brought down the king of Goguryeo.", 0.0, 2.9),
       ("누가 쏘았는지는,\\N아무도 모른다", "Who shot it, no one knows.", 3.18, 6.32)]),
    N("2", [("c02", 0, 6.04, 1.0)], 5.86, 0.5,
      [("스물아홉 해 전 겨울", "Twenty-nine years earlier, in winter,", 0.0, 1.8),
       ("왕은 이미 한 번,\\N모든 것을 잃은 적이 있었다", "the king had already lost everything once.", 2.4, 5.86)]),
    N("3", [("c03", 0.2, 8.04, 1.0)], 6.96, 0.5,
      [("연나라 왕 모용황의 4만 군사가", "Murong Huang, king of Yan, came with 40,000 men", 0.0, 1.95),
       ("험하고 좁은 남쪽 길로\\N쳐들어왔다", "by the steep, narrow southern road.", 1.95, 4.4),
       ("정예병 5만은,\\N북쪽 길에 가 있었다", "Goguryeo's 50,000 best troops were on the northern road.", 4.5, 6.96)], extra=0.4),
    N("4", [("c04", 0, 6.04, 1.0)], 5.0, 0.55,
      [("환도성이 무너졌다", "Hwando Fortress fell.", 0.0, 1.5),
       ("왕은 홀로 말을 달려,\\N골짜기로 숨었다", "The king fled alone on horseback and hid in a gorge.", 1.86, 5.0)]),
    ("5", [("c05", 0, 12.04, 1.0)], 11.8, "D", None, 0, 1.0,
     [("그 아비의 시신을 싣고,\\N그 어미를 가두어 돌아가십시오", "Take his father's body, seize his mother, and go home.", 0.3, 6.2),
      ("왕이 제 발로 찾아와\\N무릎 꿇을 것입니다", "The king will come on his own feet and kneel.", 8.0, 11.7)]),
    N("6", [("c06", 0, 10.04, 1.0)], 9.38, 0.5,
      [("그들은 왕의 아버지 무덤을 파내\\N시신을 싣고,", "They dug up his father's grave and carted off the body.", 0.0, 3.56),
       ("어머니와 왕비, 백성 5만여 명을\\N끌고 갔다", "They led away his mother, his queen and over 50,000 people.", 3.6, 7.5),
       ("궁궐은 불탔다", "The palace burned.", 7.66, 9.38)]),
    N("7", [("c07", 0, 10.04, 1.0)], 9.5, 0.45,
      [("왕은 신하를 자처하고\\N천 점이 넘는 보물을 보내,", "The king called himself Yan's subject and sent over a thousand treasures", 0.0, 3.96),
       ("시신을 돌려받았다", "to get the body back.", 3.96, 5.6),
       ("어머니가 돌아온 것은,\\N13년 뒤였다", "His mother came home 13 years later.", 5.95, 9.5)]),
    N("8", [("c08", 0, 8.04, 1.0)], 7.7, 0.5,
      [("369년, 왕은 2만 군사를 이끌고\\N남쪽으로 내려갔다", "In 369 the king led 20,000 men south.", 0.0, 5.24),
       ("이번 상대는, 백제였다", "This time the enemy was Baekje.", 5.4, 7.7)]),
    N("9", [("c09", 0, 5.05, 1.13)], 5.56, 0.45,
      [("백제에는 근초고왕이 있었다", "Baekje had King Geunchogo.", 0.0, 2.2),
       ("그는 태자를 보내,\\N고구려군을 막게 했다", "He sent the crown prince to stop them.", 2.48, 5.56)]),
    N("10", [("c10", 0.3, 9.0, 1.11)], 9.78, 0.5,
      [("그때, 고구려 진영에서\\N한 사내가 넘어왔다", "Then a man came over from the Goguryeo camp.", 0.0, 3.4),
       ("본래 백제 사람", "He was born in Baekje.", 3.8, 5.1),
       ("나라 말의 발굽을 다치게 하고,\\N벌이 두려워 달아났던 자였다", "He had injured a royal horse's hoof and fled, afraid of punishment.", 5.82, 9.78)]),
    ("11", [("c11", 0, 12.04, 1.0)], 10.6, "D", None, 0, 1.0,
     [("적이 많아 보여도,\\N숫자만 채운 군사입니다", "They look many, but most are there to fill the ranks.", 0.3, 3.9),
      ("날랜 자들은 붉은 깃발뿐입니다", "Only the men under the red banners can fight.", 4.1, 6.6),
      ("그들만 먼저 깨뜨리면,\\N나머지는 저절로 무너집니다", "Break them first, and the rest will collapse.", 6.85, 10.3)]),
    N("12", [("c12", 0, 8.04, 1.0)], 4.5, 0.9,
      [("태자는 붉은 깃발만 노렸다", "The prince went straight for the red banners.", 0.0, 1.72),
       ("붉은 깃발이 꺾이자,\\N대군이 무너졌다", "The red banners fell, and the great army broke.", 1.9, 4.5)], off=2.3, extra=0.8),
    ("13", [("c13", 0, 11.04, 1.0)], 11.0, "D", None, 0, 1.0,
     [("만족할 줄 알면 욕되지 않고,\\N그칠 줄 알면 위태롭지 않다 하였습니다", "Know contentment and avoid disgrace; know when to stop and avoid danger.", 0.3, 7.0),
      ("이미 많이 얻었는데,\\N어찌 더 구하십니까", "We have already won so much. Why seek more?", 7.3, 10.9)]),
    ("14", [("c14", 0.4, 8.04, 1.0)], 7.4, "D", None, 0, 1.0,
     [("오늘 이후로, 누가 다시\\N여기까지 올 수 있겠느냐", "After today, who will ever come this far again?", 1.3, 7.2)]),
    ("15", [("c15", 0, 7.04, 1.0)], 5.5, "D", None, 0, 1.0,
     [("적이 강가에 닿을 때까지,\\N아무도 움직이지 마라", "Until they reach the river, no one moves.", 0.8, 5.1)]),
    N("16", [("c16", 0, 3.3, 1.0), ("c16b", 0, 5.04, 1.0)], 7.26, 0.7,
      [("고구려는 다시 졌다", "Goguryeo lost again.", 0.0, 1.72),
       ("그리고 그해 겨울,\\N이번에는 백제가 올라갔다", "That winter, it was Baekje that marched north,", 2.04, 5.48),
       ("정예 3만이었다", "with 30,000 picked men.", 5.8, 7.26)], off=1.2),
    ("17", [("c17", 0, 7.04, 1.0)], 6.9, "D", None, 0, 1.0,
     [("성문을 열어라!", "Open the gates!", 1.9, 3.8),
      ("내가 직접 나가 막겠다!", "I will go out and stop them myself!", 4.0, 6.6)]),
    N("18", [("c18b", 0, 3.0, 1.0), ("c18", 0.1, 3.25, 1.0), ("c18b", 3.3, 4.6, 1.0), ("c18", 5.95, 6.95, 1.0)], 2.64, 0.85,
      [("늙은 왕은, 물러서지 않고 싸웠다", "The old king fought and did not give ground.", 0.0, 2.64)], off=3.2, extra=2.5),
    N("19", [("c19_clean", 0, 9.04, 1.0)], 9.12, 0.5,
      [("그때, 어디서 날아왔는지 모를\\N화살 하나가 왕에게 꽂혔다", "Then an arrow from nowhere struck the king.", 0.0, 4.62),
       ("그달 23일,\\N왕은 세상을 떠났다", "On the 23rd of that month, he died.", 5.2, 9.12)]),
    N("20", [("c20", 0, 5.04, 1.0)], 2.76, 0.5,
      [("근초고왕은\\N군사를 거두어 돌아갔다", "King Geunchogo gathered his army and went home.", 0.0, 2.76)], extra=0.2),
    N("21", [("c21", 0, 11.04, 1.0)], 10.92, 0.45,
      [("백 년 뒤, 백제의 개로왕은\\N이 일을 이렇게 자랑했다", "A century later, King Gaero of Baekje boasted of it:", 0.0, 4.1),
       ("우리가 그의 목을 베어,\\N매달았다고", "we cut off his head and hung it up.", 4.56, 7.1),
       ("하지만 『삼국사기』는,\\N지나친 말이라고 적었다", "But the Samguk Sagi calls that an exaggeration.", 7.86, 10.92)]),
    N("22", [("c22", 0, 2.55, 1.0), ("c22b", 0, 5.04, 1.0)], 6.94, 0.6,
      [("그리고 3년 뒤", "And three years after that,", 0.0, 1.5),
       ("죽은 왕의 증손자가,\\N3만 군사를 이끌고 내려온다", "the dead king's great-grandson comes south with 30,000 men.", 2.16, 6.94)], off=0.5),
]
CAPS = [
    ("2", "342년 · 고구려 환도성\\N고국원왕 사유 · 고구려 왕", "AD 342, Hwando Fortress · Sayu, King Gogukwon of Goguryeo", 0.4, 5.6),
    ("3", "모용황 · 전연의 왕", "Murong Huang, king of Former Yan", 5.0, 7.3),
    ("4", "단웅곡", "Danung Gorge", 2.2, 4.8),
    ("5", "한수 · 모용황의 신하\\N(대사는 원문 각색)", "Han Shou, Murong Huang's minister (line adapted)", 0.3, 5.0),
    ("6", "왕의 어머니 주씨", "Lady Ju, the king's mother", 4.6, 8.6),
    ("7", "355년 · 어머니의 귀환", "AD 355 · his mother's return", 5.6, 9.2),
    ("8", "고국원왕 39년", "Gogukwon's 39th year", 0.4, 3.8),
    ("9", "근초고왕 · 백제 왕\\N태자 수 · 훗날 근구수왕", "King Geunchogo of Baekje · Crown Prince Su, later King Geungusu", 0.3, 5.2),
    ("10", "사기 · 『삼국사기』 근구수왕조", "Sagi, from the Samguk Sagi annals of King Geungusu", 2.0, 6.0),
    ("13", "막고해 · 백제 장군\\N『도덕경』의 구절", "Mak Gohae, Baekje general · quoting the Tao Te Ching", 0.3, 5.0),
    ("14", "수곡성 서북쪽", "Northwest of Sugok Fortress", 0.2, 3.2),
    ("15", "371년 · 패하 강가\\N(대사는 각색)", "AD 371 · by the Pae River (line dramatized)", 0.2, 4.6),
    ("17", "평양성 · 371년 10월(음력)\\N(대사는 각색)", "Pyongyang Fortress, 10th lunar month, AD 371 (line dramatized)", 0.2, 4.6),
    ("19", "고국원왕 전사 · 371년", "Death of King Gogukwon · AD 371", 5.0, 8.7),
    ("21", "개로왕 · 472년 위나라에 보낸 글", "King Gaero's letter to Wei, AD 472", 0.4, 4.4),
    ("22", "다음 이야기\\N바둑 두는 첩자, 도림", "Next: Dorim, the spy who played Go", 0.3, 2.5),
]
END_CARD = ("왕을 죽인 전쟁\\N· 1편 고국원왕 ·", "Part 1: King Gogukwon")
TITLE = "왕을 죽인 전쟁 · 1편"
TITLE_END = 5.8
END_EXTRA = 2.3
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
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "15", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", p])
    parts.append(p)
    if not ONLY and abs(dur(p) - d) > 0.1:
        sys.exit(f"part {sid} is {dur(p):.2f}s, planned {d}s: rebuild it")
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
final = f"{OUT}/왕을죽인전쟁_1편_고국원왕_최종.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", f"{OUT}/joined.mp4",
     "-vf", f"ass={OUT}/subs.ass", "-af", f"volume={gain:.2f}dB,alimiter=limit=0.79:attack=1:release=60:level=disabled",
     "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
     "-c:a", "aac", "-b:a", "192k", "-ar", "48000", final])
print(f"done {final} length {dur(final):.2f}s (scenes {t0:.1f}s + end {END_EXTRA}s)")
