# remove the red stain around the arrow in YUV: soft moving mask, dark red pixels -> neutral armor grey; skin (bright) protected
import cv2,numpy as np,subprocess
SRC="hw/c19.mp4"; DST="hw/c19_clean.mp4"; W,H=720,1280
K=[(0,258,328,40),(.74,246,338,45),(1.48,224,356,55),(2.22,234,386,62),(2.96,244,406,68),(3.7,254,446,76),(4.44,279,490,84),(5.19,289,546,95),(5.93,303,598,108),(6.67,309,632,118),(7.41,319,658,128),(8.15,329,661,133),(9.1,333,666,138)]
T=np.array([k[0] for k in K]); X,Y,R=[np.array([k[i] for k in K])*1.8 for i in (1,2,3)]
r=subprocess.Popen(["ffmpeg","-loglevel","error","-i",SRC,"-f","rawvideo","-pix_fmt","yuv444p","-"],stdout=subprocess.PIPE)
p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","yuv444p","-s",f"{W}x{H}","-r","24","-i","-","-i",SRC,"-map","0:v","-map","1:a","-c:a","copy","-c:v","libx264","-preset","veryfast","-crf","12","-pix_fmt","yuv420p",DST],stdin=subprocess.PIPE)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); i=0
while True:
    b=r.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    f=np.frombuffer(b,np.uint8).reshape(3,H,W).astype(np.float32); y_,u_,v_=f
    t=i/24; x,y,q=[np.interp(t,T,v) for v in (X,Y,R)]
    d=np.sqrt(((xx-x)/q)**2+((yy-y)/(q*1.25))**2); roi=np.clip((1.3-d)/0.3,0,1)
    yb=cv2.GaussianBlur(y_,(0,0),4); dark=np.clip((92-yb)/14,0,1)
    red=np.clip((v_-129.5)/3.5,0,1)
    red=cv2.GaussianBlur(cv2.dilate(red,np.ones((5,5))),(0,0),2)
    m=roi*dark*np.clip(red*1.3,0,1)
    yn=y_+m*np.clip(62-y_,0,40)*0.55
    out=np.stack([yn,u_*(1-m)+129*m,v_*(1-m)+126.5*m])
    # left guard's cheek: cap red so the scrape reads as dirt
    if 1.8<t<6.0:
        g=np.clip((150-xx)/20,0,1)*np.clip((yy-395)/20,0,1)*np.clip((650-yy)/20,0,1)
        lo=cv2.GaussianBlur(np.clip((66-y_)/8,0,1)*np.clip((v_-131)/3,0,1),(0,0),1.5)
        c=out[2]; out[2]=c-g*np.clip(c-133.5+3.5*lo,0,None); out[0]=out[0]+g*lo*np.clip(62-y_,0,30)*0.6
    p.stdin.write(np.clip(np.rint(out),0,255).astype(np.uint8).tobytes()); i+=1
p.stdin.close(); p.wait(); print(i)
