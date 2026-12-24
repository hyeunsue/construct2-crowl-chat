"""Assemble series 3 episode 2 (King Gaero) (Happy Wan 720p). segments + narration + captions + KO/EN subtitles -> 1080x1920 mp4."""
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


def N(sid, segs, speech_end, amb, chunks, extra=0.0, off=OFF, voice=None):
    d = round(off + speech_end / TEMPO + TAIL + extra, 2)
    return (sid, segs, d, "N", f"{VO}/{voice or f'N{int(sid):02d}'}.mp3", off, amb, chunks)


SCENES = [
    N("1", [("c01a", 1.05, 4.0, 1.0), ("c01b", 0.2, 4.04, 1.0)], 5.6, 0.5,
      [("왕이 몹시 아끼던 바둑 상대", "The king's favorite Go partner", 0.0, 2.8),
       ("그는, 고구려가 보낸\\N첩자였다", "was a spy sent by Goguryeo.", 3.05, 5.6)], voice="N01s"),
    N("2", [("c02", 0, 10.04, 1.0)], 9.8, 0.5,
      [("백여 년 전, 백제와 싸우다\\N화살에 쓰러진 고구려 왕", "A century earlier, a Goguryeo king fell to an arrow fighting Baekje.", 0.0, 4.65),
       ("그 증손자 장수왕이,", "Now his great-grandson, King Jangsu,", 4.7, 6.85),
       ("백제를 무너뜨릴 첩자를\\N몰래 찾고 있었다", "was secretly seeking a spy to bring Baekje down.", 6.9, 9.8)]),
    ("3", [("c03", 0, 9.04, 1.0)], 8.7, "D", None, 0, 1.0,
     [("어리석은 소승,\\N불도는 깨치지 못했으나", "This foolish monk never grasped the Way of the Buddha,", 0.2, 4.0),
      ("나라의 은혜는 갚고 싶습니다", "but I wish to repay my country.", 4.15, 6.4),
      ("저를, 보내 주십시오", "Send me.", 6.7, 8.3)]),
    N("4", [("c04", 0, 5.04, 1.0)], 3.9, 0.55,
      [("도림은 죄를 짓고\\N쫓기는 사람인 척,", "Dorim posed as a man fleeing punishment", 0.0, 2.35),
       ("백제로 도망쳐 들어갔다", "and slipped into Baekje.", 2.4, 3.9)], extra=0.2),
    ("5", [("c05f", 0, 6.04, 1.0)], 5.85, "D", None, 0, 1.0,
     [("어려서부터 바둑을 배워,\\N제법 묘한 수를 압니다", "I have studied Go since childhood and know some subtle moves.", 0.4, 4.05),
      ("대왕께 알려 드리고 싶습니다", "I wish to share them with Your Majesty.", 4.2, 5.75)]),
    N("6", [("c06", 0, 11.04, 1.0)], 10.7, 0.4,
      [("바둑을 좋아하던 개로왕이\\N불러 두어 보니,", "King Gaero loved Go, so he called him in to play.", 0.0, 3.05),
       ("과연 나라 최고의 솜씨였다", "He was indeed the best in the land.", 3.1, 5.8),
       ("왕은 그를 귀한 손님으로 모시고,", "The king made him an honored guest", 6.1, 8.45),
       ("너무 늦게 만났다며 한탄했다", "and lamented that they had met so late.", 8.5, 10.7)]),
    ("7", [("c07", 0, 11.04, 1.0)], 10.9, "D", None, 0, 1.0,
     [("대왕의 나라는\\N산과 강과 바다가 지키는,\\N하늘이 내린 요새입니다", "Mountains, rivers and sea guard your realm: a fortress made by Heaven.", 0.4, 5.4),
      ("그런데 성은 손보지 않았고,", "Yet your walls stand unrepaired,", 5.6, 7.9),
      ("선왕의 뼈는 맨땅에\\N임시로 묻혀 있습니다", "and the late king's bones lie in a makeshift grave.", 8.15, 10.8)]),
    ("8", [("c08", 1.1, 5.04, 1.0)], 3.8, "D", None, 0, 1.0,
     [("옳다!", "You are right!", 0.35, 1.7),
      ("내가 그리하겠다!", "I shall do it!", 2.1, 3.6)]),
    N("9", [("c09a", 0.25, 6.95, 1.0), ("c09b", 0.3, 5.04, 1.0)], 10.7, 0.5,
      [("왕은 온 나라 백성을 불러내", "The king called out all his people", 0.0, 2.35),
       ("흙을 쪄서 성을 쌓고,\\N화려한 궁궐을 지었다", "to build walls of steamed earth and splendid palaces.", 2.4, 6.7),
       ("한강에서 커다란 돌을 가져와,\\N아버지의 무덤을 만들었다", "Great stones from the Han River became his father's tomb.", 7.0, 10.7)], voice="N09s"),
    N("10", [("c10", 0, 8.04, 1.0)], 7.8, 0.5,
      [("창고는 텅 비고,\\N백성은 지쳐 쓰러졌다", "The storehouses emptied and the people were exhausted.", 0.0, 4.25),
       ("나라는, 쌓아 올린 달걀보다\\N위태로웠다", "The kingdom was shakier than a stack of eggs.", 4.3, 7.8)]),
    N("11", [("c11", 0, 5.04, 1.0)], 2.9, 0.6,
      [("그리고 도림은, 사라졌다", "And then Dorim vanished.", 0.0, 2.9)], extra=0.7),
    N("12", [("c12", 0, 6.04, 1.0)], 4.8, 0.5,
      [("모든 것을 전해 들은\\N장수왕은 기뻐하며,", "Hearing it all, King Jangsu rejoiced", 0.0, 3.15),
       ("3만 군사를 일으켰다", "and raised 30,000 troops.", 3.2, 4.8)], extra=0.3),
    ("13", [("c13", 0, 14.04, 1.0)], 13.8, "D", None, 0, 1.0,
     [("내가 어리석어,\\N간사한 자의 말을 믿었다!", "I was a fool. I trusted a treacherous man!", 0.2, 3.5),
      ("백성은 지치고 군사는 약하니,\\N누가 나를 위해 싸우겠느냐", "My people are worn out, my army weak. Who would fight for me?", 3.9, 8.3),
      ("나는 여기서 죽겠다", "I will die here.", 9.0, 10.8),
      ("너는 떠나, 나라를 이어라!", "You must go, and carry on the kingdom!", 11.2, 13.3)]),
    N("14", [("c14a", 0.3, 3.35, 1.0), ("c14b", 0.15, 3.65, 1.0)], 4.3, 0.38,
      [("고구려군은 한성을 에워싸고,", "Goguryeo surrounded Hanseong", 0.0, 1.95),
       ("네 갈래로 나뉘어,\\N한꺼번에 덮쳤다", "and struck from four sides at once.", 2.0, 4.3)], extra=1.4, off=0.5),
    N("15", [("c15a", 0.2, 3.1, 1.0), ("c15b", 1.3, 5.04, 1.0)], 4.7, 0.6,
      [("바람을 타고 불을 놓아,\\N성문을 태웠다", "With the wind they set fires and burned the gate.", 0.0, 2.7),
       ("북쪽 성은, 7일 만에 무너졌다", "The north fortress fell in seven days.", 2.9, 4.7)], extra=1.4, voice="N15r"),
    ("16", [("c16r", 0.55, 5.3, 1.0)], 4.7, "D", None, 0, 1.0, []),
    N("17", [("c17", 0, 8.04, 1.0)], 5.6, 0.45,
      [("나라와 함께 죽겠다던 왕은,", "The king who swore to die with his kingdom", 0.0, 2.25),
       ("기병 수십 명만 데리고,\\N서쪽 문으로 달아났다", "fled by the west gate with a few dozen riders.", 2.3, 5.6)], extra=1.6),
    ("18", [("c18", 0, 7.04, 1.0)], 6.9, "D", None, 0, 1.0, []),
    N("19", [("c19", 0, 9.04, 1.0)], 8.8, 0.5,
      [("왕을 붙잡은 고구려 장수,\\N재증걸루", "The Goguryeo general who caught him: Jaejeung Geollu.", 0.0, 3.75),
       ("그는 본래 백제 사람이었다", "He was born in Baekje.", 3.8, 6.4),
       ("죄를 짓고, 달아났던 자였다", "He had committed a crime there and fled.", 6.5, 8.8)], voice="N19r"),
    N("20", [("c20a", 0.9, 4.2, 1.0), ("c20b", 1.1, 7.04, 1.0)], 9.0, 0.5,
      [("그는 말에서 내려, 절을 했다", "He dismounted and bowed.", 0.0, 2.9),
       ("그러고는…\\N왕의 얼굴에 세 번 침을 뱉고,", "Then he spat in the king's face three times", 3.5, 6.95),
       ("왕의 죄를 하나하나 따졌다", "and charged him with his crimes.", 7.0, 9.0)]),
    N("21", [("c21", 0, 7.04, 1.0)], 4.8, 0.6,
      [("왕은 묶인 채,\\N아차성 아래로 끌려가", "Bound, the king was taken below Acha Fortress", 0.0, 3.65),
       ("죽임을 당했다", "and put to death.", 3.7, 4.8)], extra=1.5),
    N("22", [("c22a", 0.3, 6.95, 1.0), ("c22bs", 0, 5.04, 1.0)], 10.8, 0.45,
      [("문주가 신라 군사 만 명을 얻어\\N돌아왔을 때,", "When Munju returned with 10,000 Silla troops,", 0.0, 3.35),
       ("성은 무너지고, 왕은 죽은 뒤였다", "the city had fallen and the king was dead.", 3.4, 6.7),
       ("백제는 한성을 떠나,\\N남쪽 웅진으로 서울을 옮겼다", "Baekje left Hanseong and moved its capital south to Ungjin.", 6.9, 10.8)]),
    N("23", [("c23", 0, 8.04, 1.0)], 7.6, 0.45,
      [("그리고 79년 뒤", "Then, 79 years later,", 0.0, 1.95),
       ("또 다른 백제 왕이, 한밤중에…", "another Baekje king, in the dead of night,", 2.0, 5.2),
       ("신라의 매복 속으로 들어간다", "walks into a Silla ambush.", 5.4, 7.6)]),
]
CAPS = [
    ("2", "장수왕 · 고구려 왕", "King Jangsu of Goguryeo", 4.6, 8.8),
    ("3", "도림 · 고구려 승려\\N(대사는 원문 각색)", "Dorim, a Goguryeo monk (line adapted)", 0.3, 5.0),
    ("5", "백제 한성 · 왕궁 문 앞", "Hanseong, Baekje · the palace gate", 0.3, 4.0),
    ("6", "개로왕 · 백제 왕", "King Gaero of Baekje", 0.4, 4.6),
    ("12", "475년 9월 (음력)", "9th lunar month, AD 475", 0.4, 4.4),
    ("13", "문주 · 개로왕의 아들\\N(『삼국사기』, 대사는 원문 각색)", "Munju, Gaero's son per the Samguk Sagi (line adapted)", 0.4, 5.4),
    ("14", "한성 북쪽 성", "Hanseong, the north fortress", 2.9, 5.7),
    ("16", "한성 남쪽 성", "Hanseong, the south fortress", 0.3, 3.6),
    ("19", "{\\pos(510,1090)}재증걸루\\N백제 출신 고구려 장수", "Jaejeung Geollu, Baekje-born Goguryeo general", 0.6, 5.0),
    ("21", "개로왕의 최후 · 475년", "The end of King Gaero · AD 475", 3.6, 6.2),
    ("22", "문주왕 즉위\\N웅진 · 지금의 공주", "King Munju takes the throne · Ungjin, today's Gongju", 6.9, 10.4),
    ("23", "다음 이야기\\N관산성, 성왕", "Next: Gwansan Fortress and King Seong", 0.5, 5.0),
]
END_CARD = ("왕을 죽인 전쟁\\N· 2편 개로왕 ·", "Part 2: King Gaero")
TITLE = "왕을 죽인 전쟁 · 2편"
TITLE_END = 5.4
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
final = f"{OUT}/왕을죽인전쟁_2편_개로왕_최종.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", f"{OUT}/joined.mp4",
     "-vf", f"ass={OUT}/subs.ass", "-af", f"volume={gain:.2f}dB,alimiter=limit=0.79:attack=1:release=60:level=disabled",
     "-c:v", "libx264", "-preset", "fast", "-crf", "20", "-maxrate", "4200k", "-bufsize", "8400k", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
     "-c:a", "aac", "-b:a", "192k", "-ar", "48000", final])
print(f"done {final} length {dur(final):.2f}s (scenes {t0:.1f}s + end {END_EXTRA}s)")
