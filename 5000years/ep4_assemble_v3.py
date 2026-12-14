"""Assemble episode 4 v3 (Happy Wan 720p). segments + narration + captions + KO/EN subtitles -> 1080x1920 mp4."""
import os, subprocess, sys

EP = os.path.dirname(os.path.abspath(__file__))
HW, VO3, VO, A, OUT = f"{EP}/hw", f"{EP}/vo3", f"{EP}/vo", f"{EP}/aud", f"{EP}/out3"
os.makedirs(OUT, exist_ok=True)

# kind: N = narration over clip, D = dialogue (clip's own lip-synced audio)
# (scene, [(clip, start, end, slow)], duration, kind, voice, voice offset, ambient vol, chunks)
# chunk = (ko, en, start, end[, caption]) relative to voice start (N) or scene start (D/caption)
SCENES = [
    ("1", [("s01", 0, 6.04, 1.0)], 6.0, "N", f"{VO3}/N1.wav", 0.4, 0.5,
     [("고조선의 마지막 왕은…", "The last king of Gojoseon...", 0.0, 1.9),
      ("자기 신하의 손에 죽었다", "died by his own minister's hand.", 1.9, 5.4)]),
    ("2", [("s02", 0, 7.04, 1.0)], 7.0, "N", f"{VO3}/N2.wav", 0.4, 0.5,
     [("한나라 대군이 왕검성을\\N에워싼 지 몇 달", "For months, a vast Han army besieged Wanggeom.", 0.0, 3.4),
      ("성은 끝내\\N무너지지 않았다", "The fortress still would not fall.", 3.6, 6.5)]),
    ("3", [("s03", 0, 8.04, 1.0)], 8.0, "N", f"{VO3}/N3.wav", 0.4, 0.8,
     [("한나라는 두 군대를 하나로 합쳐,", "Han merged its two armies into one,", 0.0, 2.0),
      ("총공격을 퍼부었다", "and threw everything into the assault.", 2.0, 4.6)]),
    ("4", [("s04", 0, 8.04, 1.0)], 8.0, "D", None, 0, 1.0,
     [("왕은 끝내\\N항복하지 않을 것이오", "The king will never surrender.", 0.05, 3.95),
      ("이대로 가면…\\N우리는 모두 죽습니다", "If this goes on... we all die.", 4.0, 7.9)]),
    ("5", [("s05", 0, 6.04, 1.0)], 6.0, "D", None, 0, 1.0,
     [("나는 항복하지 않는다", "I will not surrender.", 0.0, 2.75),
      ("이 성이,\\N나의 무덤이다", "This fortress will be my grave.", 2.8, 5.95)]),
    ("6", [("s06", 0, 7.04, 1.17)], 8.2, "N", f"{VO3}/N6.wav", 0.3, 0.6,
     [("함께 모의한 세 사람은\\N한나라로 달아났다", "The three who plotted with him fled to Han.", 0.0, 3.3),
      ("그리고 참은…\\N사람을 보내 왕을 죽였다", "And Cham... sent men to kill the king.", 3.5, 7.7)]),
    ("7", [("s07", 0, 7.04, 1.0)], 7.0, "D", None, 0, 1.0,
     [("왕은 죽었습니다", "The king is dead.", 0.0, 2.2),
      ("이제…\\N항복하겠습니다", "Now... we surrender.", 2.8, 6.0)]),
    ("8", [("s08", 0, 6.04, 1.16)], 7.0, "N", f"{VO3}/N8.wav", 0.3, 0.4,
     [("그런데 왕검성은\\N열리지 않았다", "And yet, Wanggeom did not open.", 0.0, 3.3),
      ("우거왕의 대신 성기가\\N다시 일어섰다", "Seonggi, King Ugeo's minister, rose again.", 3.6, 6.6)]),
    ("9", [("s09", 0, 5.04, 1.0)], 5.0, "D", None, 0, 1.0,
     [("왕은 죽었어도,", "The king may be dead,", 0.0, 1.9),
      ("고조선은 아직\\N죽지 않았다!", "but Gojoseon is not!", 2.0, 4.95)]),
    ("10", [("s10", 0, 6.04, 1.0)], 6.0, "N", f"{VO3}/N10.wav", 0.4, 0.8,
     [("성기는 군사를 이끌고,\\N다시 관리들을 공격했다", "Seonggi led his men against the officials again.", 0.0, 3.4)]),
    ("11", [("s11", 0, 3.0, 2.0), ("s11", 3.0, 7.04, 1.1)], 10.45, "N", f"{VO3}/N11.wav", 0.3, 0.5,
     [("한나라는 우거왕의 아들과\\N재상 노인의 아들을 앞세워", "Han sent out King Ugeo's son and minister Noin's son", 0.0, 3.5),
      ("백성을 달랬다", "to win over the people.", 3.5, 5.6),
      ("성기는…\\N같은 고조선 사람들 손에 죽었다", "Seonggi... was killed by his own people.", 5.8, 10.1)]),
    ("12", [("s12", 0, 7.04, 1.0)], 7.0, "N", f"{VO3}/N12.wav", 0.4, 0.5,
     [("그렇게 고조선은 무너졌다", "And so Gojoseon fell.", 0.0, 2.3),
      ("한나라는 그 땅에\\N네 개의 군을 두었다", "Han divided its land into four commanderies.", 2.4, 6.5)]),
    ("13", [("s131", 0, 3.4, 1.0), ("s132", 0, 5.04, 1.0)], 8.4, "N", f"{VO}/N14.wav", 0.3, 0.4,
     [("왕을 죽인 참은\\N제후가 되었다", "Cham, who killed the king, was made a marquis.", 0.0, 2.9),
      ("그리고 이긴 장수 순체는…\\N처형당했다", "And Xun Zhi, the victor... was executed.", 3.3, 7.4)]),
    ("14", [("s14", 0, 6.04, 1.0)], 6.0, "N", f"{VO3}/N14.wav", 0.4, 0.6,
     [("사마천은 이렇게 적었다", "Sima Qian wrote:", 0.0, 2.0),
      ("두 군대 모두,\\N욕되었다", "\"Both armies were disgraced.\"", 2.1, 5.5)]),
]
# info captions (scene, ko, en, start, end) relative to scene start
CAPS = [
    ("2", "기원전 108년 · 왕검성", "108 BC · Wanggeom fortress", 0.3, 6.8),
    ("4", "니계상 참 · 고조선의 재상", "Cham, minister of Gojoseon", 0.2, 3.9),
    ("5", "우거왕 · 고조선의 마지막 왕", "King Ugeo, last king of Gojoseon", 0.2, 2.8),
    ("7", "한나라 장군 순체", "Han general Xun Zhi", 0.2, 3.5),
    ("8", "성기 · 우거왕의 대신", "Seonggi, King Ugeo's minister", 3.9, 6.9),
    ("12", "기원전 108년 · 고조선 멸망", "108 BC · Gojoseon falls", 0.3, 6.9),
    ("14", "사마천 『사기』 조선열전", "Sima Qian, Records of the Grand Historian", 2.5, 5.9),
]
END_CARD = ("고조선은 왜 무너졌나\\N· 끝 ·", "The End")
TITLE = "고조선은 왜 무너졌나 · 4편 (완결)"
TITLE_END = 5.8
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
final = f"{OUT}/고조선_4편_최종_v3.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", f"{OUT}/joined.mp4",
     "-vf", f"ass={OUT}/subs.ass", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.84:level=disabled",
     "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
     "-c:a", "aac", "-b:a", "192k", "-ar", "48000", final])
print(f"done {final} length {dur(final):.2f}s (scenes {t0:.1f}s + end {END_EXTRA}s)")
