"""Assemble series 2 episode 2 (Goguryeo) (Happy Wan 720p). segments + narration + captions + KO/EN subtitles -> 1080x1920 mp4."""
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


def nd(speech_end, extra=0.0):
    return round(OFF + speech_end / TEMPO + TAIL + extra, 2)


def N(sid, segs, speech_end, amb, chunks, extra=0.0):
    return (sid, segs, nd(speech_end, extra), "N", f"{VO}/N{int(sid):02d}.mp3", OFF, amb, chunks)


SCENES = [
    N("1", [("c01", 0, 6.04, 1.0)], 4.62, 0.6,
      [("강 앞에서 길이 끊겼다", "At the river, the road ran out.", 0.0, 1.3),
       ("다리는 없고,\\N뒤에서는 추격병이 닥쳐오고 있었다", "No bridge, and pursuers closing in behind.", 1.3, 4.62)]),
    N("2", [("c02", 0, 6.04, 1.0)], 5.26, 0.5,
      [("이 사내의 이름은 주몽", "This man's name was Jumong.", 0.0, 1.7),
       ("그의 이야기는,\\N알 하나에서 시작된다", "His story begins with an egg.", 2.4, 5.26)]),
    N("3", [("c03", 0, 11.04, 1.0)], 9.5, 0.5,
      [("『삼국사기』에 따르면,", "According to the Samguk Sagi,", 0.0, 1.16),
       ("동부여의 금와왕은 하백의 딸\\N유화를 방 안에 가두었다", "King Geumwa of East Buyeo locked Yuhwa, Habaek's daughter, in a room.", 1.16, 5.72),
       ("그런데 햇빛이\\N그녀를 따라다니며 비추었다", "But the sunlight followed her and shone on her.", 6.32, 9.5)]),
    N("4", [("c04", 0, 8.04, 1.0)], 6.86, 0.5,
      [("그 일로 아이를 가진 유화는,\\N알 하나를 낳았다", "Yuhwa conceived, and laid an egg,", 0.0, 3.42),
       ("다섯 되만큼이나 되는\\N커다란 알이었다", "a huge egg, as big as five measures of grain.", 3.98, 6.86)]),
    N("5", [("c05", 0, 6.6, 1.0), ("c05c", 0.6, 3.6, 1.0), ("c05b", 2.5, 6.0, 1.0)], 12.8, 0.5,
      [("금와왕은 그 알을\\N개와 돼지에게 던져 주었다", "King Geumwa threw the egg to the dogs and pigs.", 0.0, 3.5),
       ("개도 돼지도 먹지 않았다", "Neither dogs nor pigs would eat it.", 4.28, 6.32),
       ("길에 버리자\\N소와 말이 피해 갔고,", "On the road, cattle and horses stepped around it;", 6.96, 9.42),
       ("들판에 버리자\\N새들이 날개로 덮어 주었다", "in the field, birds covered it with their wings.", 9.94, 12.8)]),
    N("6", [("c06", 0, 10.04, 1.0)], 8.66, 0.5,
      [("왕이 깨뜨리려 해도\\N깨지지 않자,", "When the king could not break it,", 0.0, 2.22),
       ("알은 어머니에게 돌아갔다", "the egg was given back to its mother.", 2.22, 4.42),
       ("그리고… 사내아이가\\N껍질을 깨고 나왔다", "And then... a boy broke out of the shell.", 5.06, 8.66)]),
    N("7", [("c07", 0, 10.04, 1.0)], 8.54, 0.5,
      [("일곱 살에 스스로\\N활과 화살을 만들어,", "At seven he made his own bow and arrows,", 0.0, 2.72),
       ("쏘는 족족 맞혔다", "and hit everything he shot at.", 2.72, 4.5),
       ("부여 말로 활 잘 쏘는 사람을,\\N주몽이라 했다", "In Buyeo, a fine archer was called 'jumong'.", 5.06, 8.54)]),
    ("8", [("c08", 0, 6.04, 1.0)], 6.04, "D", None, 0, 1.0,
     [("주몽은 사람이 낳은\\N자가 아닙니다", "Jumong was not born of a human.", 0.9, 2.45),
      ("일찍 없애지 않으면,\\N훗날 큰 화가 될 것입니다", "If he is not removed early, he will bring disaster.", 3.0, 5.95)]),
    N("9", [("c09", 0, 11.04, 1.0)], 10.5, 0.5,
      [("왕은 듣지 않았다", "The king did not listen.", 0.0, 1.36),
       ("그런데 사냥에서, 적은 화살을 받고도\\N주몽이 짐승을 아주 많이 잡자,", "But on a hunt, given few arrows, Jumong still took a great many beasts,", 1.72, 7.22),
       ("왕자들과 신하들은\\N또다시 그를 죽이려 했다", "and the princes and ministers plotted again to kill him.", 7.22, 10.5)]),
    ("10", [("c10", 0, 9.04, 1.0)], 8.8, "D", None, 0, 1.0,
     [("나라 사람들이\\N너를 해치려 한다", "The people of this land mean to harm you.", 0.0, 2.6),
      ("여기 남아 욕을 당하느니,", "Rather than stay here and be disgraced,", 3.64, 5.2),
      ("멀리 가서 큰일을 이루어라", "go far away and do great things.", 5.7, 8.7)]),
    N("11", [("c11", 0, 9.04, 1.0)], 7.66, 0.5,
      [("주몽은 오이, 마리, 협보\\N세 친구와 함께 달아났다", "Jumong fled with three friends: Oi, Mari and Hyeopbo.", 0.0, 4.58),
       ("그리고… 그 강 앞에 이르렀다", "And then... he reached that river.", 4.74, 7.66)]),
    ("12", [("c12", 0, 11.04, 1.0)], 10.8, "D", None, 0, 1.0,
     [("나는 천제의 아들이요,\\N하백의 외손입니다!", "I am the son of the Heavenly Emperor, grandson of Habaek!", 0.0, 4.4),
      ("오늘 달아나는데,\\N쫓는 자들이 닥쳤습니다", "I flee today, and my pursuers are upon me.", 5.6, 8.5),
      ("어찌하면 좋습니까!", "What shall I do?", 9.3, 10.7)]),
    N("13", [("c13", 0, 11.04, 1.0)], 9.94, 0.6,
      [("그러자 물고기와 자라가 떠올라\\N다리를 이루었다", "Then fish and turtles rose up and formed a bridge.", 0.0, 3.58),
       ("주몽이 건너자\\N다리는 흩어졌고,", "Once Jumong had crossed, the bridge broke apart,", 4.54, 6.84),
       ("뒤쫓던 기병들은\\N끝내 건너지 못했다", "and the pursuing horsemen could not cross.", 6.84, 9.94)]),
    N("14", [("c14", 0, 11.04, 1.0)], 9.86, 0.5,
      [("주몽은 졸본천에 이르러,\\N비류수 가에 초막을 짓고", "Reaching Jolbon, Jumong built a hut by the Biryu River", 0.0, 3.9),
       ("나라를 세웠다", "and founded a kingdom.", 3.9, 5.08),
       ("나라 이름은 고구려", "He named it Goguryeo.", 5.44, 7.18),
       ("그때 나이 스물둘이었다", "He was twenty-two.", 7.8, 9.86)]),
    N("15", [("c15", 0, 10.04, 1.0)], 8.7, 0.7,
      [("땅이 말갈 부족과 맞닿아 있어\\N약탈이 걱정되자,", "The land bordered the Malgal tribes; fearing raids,", 0.0, 3.4),
       ("주몽은 그들을 몰아냈다", "Jumong drove them off.", 3.4, 5.56),
       ("말갈은 두려워\\N감히 넘보지 못했다", "Afraid, the Malgal never dared to trespass.", 6.0, 8.7)]),
    ("16", [("c16", 0, 9.04, 1.0)], 8.6, "D", None, 0, 1.0,
     [("땅이 좁아\\N두 임금을 둘 수 없습니다", "The land is too small for two kings.", 0.0, 4.16),
      ("내 밑으로 들어오는 게\\N어떻습니까?", "Why not come under me?", 4.56, 8.5)]),
    N("17", [("c17", 0, 10.04, 1.0)], 9.38, 0.6,
      [("주몽은 화가 나 송양과 말로 다투고,\\N활쏘기로 겨루었다", "Angered, Jumong argued with Songyang and they competed at archery.", 0.0, 4.14),
       ("송양은 당해 내지 못했고,", "Songyang could not match him,", 4.8, 6.88),
       ("이듬해 나라를 바쳐 항복했다", "and the next year he surrendered his country.", 6.88, 9.38)]),
    N("18", [("c18", 0, 13.04, 1.0)], 12.64, 0.5,
      [("왕이 된 지 19년째 되던 해,", "In the 19th year of his reign,", 0.0, 2.08),
       ("부여에서 주몽의 아들 유리가\\N어머니와 함께 도망쳐 왔다", "his son Yuri escaped from Buyeo with his mother.", 2.08, 6.64),
       ("주몽은 그를 태자로 세웠고,", "Jumong made him crown prince,", 6.94, 9.16),
       ("그해 가을,\\N마흔의 나이로 세상을 떠났다", "and that autumn he died, aged forty.", 9.16, 12.64)]),
    N("19", [("c19", 0, 13.04, 1.0)], 12.58, 0.5,
      [("그런데 주몽에게는 졸본에서 얻은\\N두 아들, 비류와 온조가 있었다", "But Jumong had two sons from Jolbon: Biryu and Onjo.", 0.0, 5.34),
       ("태자에게 밀려날까 두려웠던\\N두 형제는… 남쪽으로 떠났다", "Fearing the crown prince would push them aside, the brothers went south.", 5.92, 10.36),
       ("다음 이야기, 백제", "Next: Baekje.", 11.04, 12.7)], extra=0.3),
]
CAPS = [
    ("2", "주몽 · 훗날 고구려를 세운\\N동명성왕", "Jumong, later King Dongmyeong, founder of Goguryeo", 0.4, 5.0),
    ("3", "유화 · 하백의 딸", "Yuhwa, daughter of Habaek", 2.6, 6.2),
    ("5", "금와왕 · 동부여의 왕", "King Geumwa of East Buyeo", 0.3, 3.6),
    ("8", "대소 · 금와왕의 맏아들", "Daeso, King Geumwa's eldest son", 0.3, 3.4),
    ("10", "대사는 원문 각색", "Line adapted from the record", 0.2, 3.2),
    ("14", "고구려 건국 · 기원전 37년\\N(『삼국사기』)", "Goguryeo founded, 37 BC (Samguk Sagi)", 5.4, 9.6),
    ("15", "말갈 · 이웃 부족", "Malgal, a neighbouring people", 0.3, 3.6),
    ("16", "송양 · 비류국 왕", "Songyang, king of Biryu", 0.3, 3.6),
    ("18", "유리 · 주몽의 아들", "Yuri, Jumong's son", 2.4, 6.6),
]
END_CARD = ("삼국은 어떻게 시작됐나\\N· 2편 고구려 ·", "Part 2: Goguryeo")
TITLE = "삼국은 어떻게 시작됐나 · 2편"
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
final = f"{OUT}/삼국_2편_고구려_최종.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", f"{OUT}/joined.mp4",
     "-vf", f"ass={OUT}/subs.ass", "-af", f"volume={gain:.2f}dB,alimiter=limit=0.79:attack=1:release=60:level=disabled",
     "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
     "-c:a", "aac", "-b:a", "192k", "-ar", "48000", final])
print(f"done {final} length {dur(final):.2f}s (scenes {t0:.1f}s + end {END_EXTRA}s)")
