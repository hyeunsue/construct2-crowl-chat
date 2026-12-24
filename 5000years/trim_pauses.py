# gap.py in out [max_gap] : shorten silences longer than max_gap, keep speech untouched
import sys,subprocess,re
i,o=sys.argv[1:3];G=float(sys.argv[3]) if len(sys.argv)>3 else .5
e=subprocess.run(["ffmpeg","-hide_banner","-i",i,"-af","silencedetect=n=-38dB:d=0.2","-f","null","-"],capture_output=True,text=True).stderr
S=list(map(float,re.findall(r"silence_start: ([\d.]+)",e)));E=list(map(float,re.findall(r"silence_end: ([\d.]+)",e)))
D=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",i],capture_output=True,text=True).stdout)
cut=[]
for k,s in enumerate(S):
    en=E[k] if k<len(E) else D
    g=0.06 if s<0.05 else G
    if en-s>g: cut.append((s+g*.55 if s>=.05 else 0,en-g*.45 if s>=.05 else en-g))
keep=[];t=0
for a,b in cut:
    if a>t: keep.append((t,a))
    t=b
keep.append((t,D))
fl="".join(f"[0]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.008,afade=t=out:st={max(0,b-a-.008):.3f}:d=0.008[a{n}];" for n,(a,b) in enumerate(keep))
fl+="".join(f"[a{n}]" for n in range(len(keep)))+f"concat=n={len(keep)}:v=0:a=1[o]"
subprocess.run(["ffmpeg","-y","-loglevel","error","-i",i,"-filter_complex",fl,"-map","[o]","-b:a","192k",o],check=True)
print(o,round(D,2),"->",round(sum(b-a for a,b in keep),2))
