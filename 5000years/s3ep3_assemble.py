"""Assemble series 3 episode 3 (King Seong) (Happy Wan 720p). segments + narration + captions + KO/EN subtitles -> 1080x1920 mp4."""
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
    N("1", [("c01a", 0.3, 3.3, 1.0), ("c01b", 0.2, 4.04, 1.0)], 6.0, 0.5,
      [("백제 왕의 목을 벤 사람은,\\N장군이 아니었다", "The man who beheaded the king of Baekje was no general.", 0.0, 3.6),
       ("말을 먹이던, 노비였다", "He was a slave who fed horses.", 4.0, 6.0)]),
    N("2", [("c02r", 0, 7.04, 1.0)], 7.0, 0.5,
      [("76년 전 고구려에 빼앗긴 한성", "Hanseong, lost to Goguryeo 76 years before.", 0.0, 3.8),
       ("백제 성왕이 마침내,\\N그 땅을 되찾았다", "At last King Seong of Baekje won that land back.", 4.1, 7.0)]),
    N("3", [("c03", 0, 6.04, 1.0)], 5.2, 0.5,
      [("그런데 2년 뒤,", "But two years later,", 0.0, 1.8),
       ("함께 싸운 신라가\\N그 땅을 차지해 버렸다", "Silla, his ally in that war, took the land for itself.", 1.85, 5.2)]),
    N("4", [("c04", 0, 8.04, 1.0)], 7.3, 0.5,
      [("석 달 뒤, 성왕은 오히려 딸을\\N신라 왕에게 시집보냈다", "Three months later, he gave his daughter to Silla's king.", 0.0, 5.2),
       ("까닭은, 기록에 없다", "The records do not say why.", 5.6, 7.3)]),
    ("5a", [("c05a", 0.6, 6.7, 1.0)], 6.1, "D", None, 0, 1.0,
     [("하늘이 아직,\\N때를 주지 않았습니다", "Heaven has not yet given us the moment.", 0.4, 3.1),
      ("화가 미칠까, 두렵습니다", "I fear disaster will come.", 3.8, 5.95)]),
    ("5b", [("c05b", 0.2, 6.8, 1.0)], 6.6, "D", None, 0, 1.0,
     [("늙으셨군요", "You have grown old.", 0.3, 1.8),
      ("무엇이 그리 겁나십니까!", "What frightens you so?", 2.15, 4.0),
      ("두려울 것이\\N무엇이란 말입니까!", "What is there to fear?", 4.35, 6.4)]),
    N("6", [("c06a", 0, 3.4, 1.0), ("c06b", 0, 7.04, 1.0)], 4.0, 0.6,
      [("여창은 신라로 쳐들어갔다", "Yeochang marched into Silla.", 0.0, 2.2),
       ("맞서 싸운 신라군은, 패했다", "The Silla army that met him was beaten.", 2.4, 4.0)], extra=4.6),
    N("7", [("c07", 0, 7.04, 1.0)], 6.6, 0.5,
      [("그러나 싸움은 길어졌다", "But the war dragged on.", 0.0, 2.7),
       ("여창은 오랫동안,\\N제대로 먹지도, 자지도 못했다", "For a long time he could neither eat nor sleep properly.", 2.8, 6.6)]),
    ("8", [("c08", 0.1, 7.2, 1.0)], 7.1, "D", None, 0, 1.0,
     [("아비가 되어, 자식에게\\N사랑을 다 주지 못했구나", "I am his father, yet I never gave him all my love.", 0.3, 3.9),
      ("내가 가서,\\N그 아이를 만나야겠다", "I must go to him myself.", 4.45, 6.9)]),
    N("9", [("c09", 0, 7.04, 1.0)], 5.9, 0.5,
      [("왕을 따른 군사는, 겨우 50명", "Only fifty soldiers went with the king.", 0.0, 3.0),
       ("왕은 한밤중에,\\N구천에 이르렀다", "In the dead of night he reached Gucheon.", 3.05, 5.9)], extra=0.3),
    N("10", [("c10", 0, 7.04, 1.0)], 7.1, 0.5,
      [("하지만 신라는, 왕이 온다는 것을\\N알고 있었다", "But Silla knew the king was coming.", 0.0, 4.6),
       ("온 나라의 군사를 모아,\\N길을 끊었다", "It gathered troops from all the land and cut the road.", 4.8, 7.1)]),
    ("11", [("c11a", 0, 3.9, 1.0), ("c11br", 0, 4.95, 1.0), ("c11b", 5.36, 6.26, 1.3)], 10.0, "D", None, 0, 1.0, []),
    N("12", [("c12", 0, 11.04, 1.0)], 10.4, 0.45,
      [("왕은 사로잡혔다", "The king was captured.", 0.0, 2.0),
       ("신라는 일부러, 말 먹이는\\N노비에게 칼을 맡겼다", "On purpose, Silla gave the sword to a groom, a slave.", 2.3, 6.4),
       ("천한 노비가 왕을 죽이면,\\N후세가 잊지 못할 것이라며", "If a lowly slave killed a king, they said, no one would ever forget it.", 6.7, 10.4)]),
    ("13", [("c13", 1.0, 5.0, 1.0)], 4.0, "D", None, 0, 1.0,
     [("왕의 머리를,\\N베게 해 주십시오", "Let me cut off the king's head.", 0.85, 3.8)]),
    ("14", [("c14r", 0.4, 4.7, 1.0)], 4.3, "D", None, 0, 1.0,
     [("왕의 머리는,\\N노비의 손에 줄 수 없다", "A king's head is not for a slave's hand.", 0.45, 3.7)]),
    ("15", [("c15", 1.2, 7.0, 1.0)], 5.8, "D", None, 0, 1.0,
     [("우리 나라 법에,\\N맹세를 어긴 자는,", "Under our country's law, a man who breaks his oath,", 0.65, 2.95),
      ("왕이라도,\\N노비의 손에 죽습니다", "even a king, dies by a slave's hand.", 3.45, 5.7)]),
    ("16", [("c16", 0.5, 8.0, 1.0)], 7.5, "D", None, 0, 1.0,
     [("늘, 뼈에 사무치는 아픔을\\N안고 살았다", "I have always lived with a pain that cuts to the bone.", 0.45, 3.4),
      ("허나, 구차하게\\N살지는 않겠다", "But I will not cling to life in shame.", 5.05, 7.3)]),
    N("17", [("c17r", 0, 6.04, 1.0)], 4.6, 0.55,
      [("다른 기록에는,", "In another account,", 0.0, 1.3),
       ("왕이 스스로 칼을 풀어,\\N그에게 건넸다고 한다", "the king untied his own sword and handed it to him.", 1.35, 4.6)], extra=0.8),
    ("18", [("c18", 0, 5.04, 1.0)], 4.9, "D", None, 0, 1.0, []),
    N("19", [("c19a", 0, 4.2, 1.0), ("c19b", 0, 7.04, 1.0)], 8.7, 0.5,
      [("신라 장수 김무력이,\\N백제군을 휩쓸었다", "Silla's general Kim Muryeok swept the Baekje army away.", 0.0, 4.0),
       ("『삼국사기』에 적힌\\N백제군 전사자는, 29,600명", "The Samguk Sagi counts 29,600 Baekje dead.", 4.4, 8.7)], extra=1.2),
    N("20", [("c20", 0, 8.04, 1.0)], 7.7, 0.5,
      [("포위된 여창은 샛길로,\\N간신히 달아났다", "Surrounded, Yeochang barely escaped by a side path.", 0.0, 4.2),
       ("자신을 만나러 오던 아버지는,", "The father who was coming to see him", 4.5, 6.55),
       ("돌아오지 못했다", "never came back.", 6.6, 7.7)]),
    N("21", [("c21", 0, 5.04, 1.0)], 4.3, 0.5,
      [("신라는 왕의 머리뼈를,\\N관청 계단 아래 묻었다고도 한다", "Silla is also said to have buried his skull under the steps of a government hall.", 0.0, 4.3)]),
    N("22a", [("c22a", 0, 6.04, 1.0)], 5.4, 0.5,
      [("여창은 신하들에게, 아버지를 위해", "For his father's sake, Yeochang told his ministers,", 0.0, 2.8),
       ("머리를 깎고\\N스님이 되겠다고 했다", "he would shave his head and become a monk.", 2.8, 5.4)], voice="N22"),
    ("22b", [("c22b", 0.9, 9.0, 1.0)], 8.1, "D", None, 0, 1.0,
     [("노인들의 말을 들으셨더라면,", "If only you had listened to the old men,", 0.55, 3.45),
      ("어찌, 이 지경이 되었겠습니까", "how could it have come to this?", 3.95, 7.1)]),
    N("23", [("k1", 0, 2.4, 1.0), ("k2", 0, 2.2, 1.0), ("c16", 3.6, 5.3, 1.28)], 6.8, 0.25,
      [("고구려도, 백제도, 신라도", "Goguryeo, Baekje, Silla.", 0.0, 3.2),
       ("삼국은 모두, 남의 왕을 죽인\\N나라가 되었다", "All three kingdoms had now killed another's king.", 3.25, 6.8)]),
    N("24", [("c24r", 0, 6.04, 1.0)], 5.4, 0.5,
      [("그리고 백여 년 뒤", "Then, a century later,", 0.0, 2.1),
       ("김무력의 손자가,\\N백제를 무너뜨리러 온다", "Kim Muryeok's grandson comes to bring Baekje down.", 2.4, 5.4)], extra=0.3),
]
CAPS = [
    ("1", "『일본서기』의 기록", "As told in the Nihon Shoki", 3.0, 6.0),
    ("2", "성왕 · 백제 왕\\N551년", "King Seong of Baekje · AD 551", 0.4, 5.4),
    ("3", "553년 · 신라가 새 고을\\N'신주'를 두다", "AD 553 · Silla sets up a new province, Sinju", 0.4, 5.0),
    ("4", "성왕의 딸\\N신라 진흥왕의 소비(小妃)가 되다", "His daughter becomes a lesser queen of King Jinheung", 0.5, 5.2),
    ("5a", "554년 · 백제 사비\\N원로 신하", "AD 554 · Sabi, Baekje · an elder minister", 0.3, 4.8),
    ("5b", "여창 · 성왕의 맏아들\\N훗날 위덕왕", "Yeochang, his eldest son, later King Wideok", 0.3, 5.0),
    ("6", "관산성 · 지금의 충북 옥천", "Gwansan Fortress, today's Okcheon", 0.4, 4.6),
    ("8", "사비 왕궁\\N(대사는 원문 각색)", "The palace at Sabi (line adapted)", 0.4, 4.6),
    ("9", "구천(狗川)\\N옥천 부근으로 추정", "Gucheon, thought to be near Okcheon", 1.6, 5.6),
    ("12", "고도(苦都)\\N좌지촌의 말 먹이는 노비", "Godo, a slave groom of Jwaji village", 3.0, 8.0),
    ("17", "『일본서기』에 함께 실린\\N다른 이야기", "Another version in the Nihon Shoki", 0.3, 4.6),
    ("18", "성왕의 최후 · 554년\\N『삼국사기』는 신라 삼년산군의\\N도도(都刀)가 죽였다고 전한다", "The Samguk Sagi says Dodo of Samnyeonsan killed him", 0.3, 4.7),
    ("19", "김무력\\N신라 신주의 군주(軍主)", "Kim Muryeok, military governor of Sinju, Silla", 0.4, 4.2),
    ("21", "『일본서기』에 함께 실린\\N다른 이야기", "Another version in the Nihon Shoki", 0.3, 4.2),
    ("22a", "555년 · 백제", "AD 555 · Baekje", 0.3, 4.0),
    ("23", "371 고국원왕", "King Gogugwon of Goguryeo", 0.1, 2.3),
    ("23", "475 개로왕", "King Gaero of Baekje", 2.45, 4.5),
    ("23", "554 성왕", "King Seong of Baekje", 4.65, 6.7),
    ("24", "김유신", "Kim Yusin", 2.6, 5.4),
]
END_CARD = ("왕을 죽인 전쟁\\N· 완결 ·", "The End")
TITLE = "왕을 죽인 전쟁 · 3편 (완결)"
TITLE_END = 2.9
END_EXTRA = 2.0
ONLY = set(sys.argv[1:])  # optional: build only these scenes' parts (for checks)


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"FAILED: {' '.join(cmd)}\n{r.stderr[-2000:]}")
    return r


def dur(path):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]).stdout)


def vlen(path):
    """exact picture length: frames / 30"""
    return int(run(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries", "stream=nb_read_packets",
                    "-of", "csv=p=0", path]).stdout.strip().strip(",")) / 30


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
    if not ONLY:
        d = vlen(p)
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
# picture and sound are joined separately, each part cut to its exact frame count:
# joining the AAC parts directly let the sound slip about 0.02 s per scene (0.6 s by the end)
lens = [vlen(p) for p in parts]
open(lst, "w").write("".join(f"file '{p}'\nduration {n:.6f}\n" for p, n in zip(parts, lens)))
wav = b""
for p, n in zip(parts, lens):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vn", "-f", "s16le", "-ac", "2", "-ar", "48000", "-"], capture_output=True, check=True).stdout
    size = round(n * 48000) * 4
    wav += raw[:size].ljust(size, b"\0")
open(f"{OUT}/joined.pcm", "wb").write(wav)
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-f", "s16le", "-ac", "2", "-ar", "48000", "-i", f"{OUT}/joined.pcm",
     "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "pcm_s16le", f"{OUT}/joined.mov"])
# static gain to -14 LUFS (one-pass loudnorm overshot at the start)
import re
m = run(["ffmpeg", "-nostats", "-i", f"{OUT}/joined.mov", "-vn", "-af", "ebur128", "-f", "null", "-"]).stderr
gain = -14.0 - float(re.findall(r"I:\s+(-?[\d.]+) LUFS", m)[-1])
final = f"{OUT}/왕을죽인전쟁_3편_성왕_최종.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", f"{OUT}/joined.mov",
     "-vf", f"ass={OUT}/subs.ass", "-af", f"volume={gain:.2f}dB,alimiter=limit=0.79:attack=1:release=60:level=disabled",
     "-c:v", "libx264", "-preset", "fast", "-crf", "20", "-maxrate", "4200k", "-bufsize", "8400k", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
     "-c:a", "aac", "-b:a", "192k", "-ar", "48000", final])
print(f"done {final} length {dur(final):.2f}s (scenes {t0:.1f}s + end {END_EXTRA}s)")
