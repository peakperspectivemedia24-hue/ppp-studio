import sys,subprocess,os
sys.path.insert(0,"/home/claude/ppp-studio/brand-kit")
import reel3 as R
from brand import *
W,H,FPS,DUR=1080,1920,30,19.5
new,stack_center,punch=R.new,R.stack_center,R.punch
def sub(d,t,y,fill,size=46):
    f=I("Bold",size); b=ink(d,t,f); d.text(((W-b[2])//2,y),t,font=f,fill=fill)
import math
SCN=[("MORNING","east-facing rooms",(-1,),CREAM,INK),("LATE AFTERNOON","west-facing balconies",(1,),CREAM,INK),("AFTER SUNSET","facade & lobby, lights on",(0,),INK,CREAM)]
AMB=(255,196,92)
def scene(im,d,i,lt,fg):
    # ground + building
    gy=1500; bx0,bx1=W//2-190,W//2+190; by0=1010
    cx,cy,rad=W//2,gy,430
    # dashed arc
    for k in range(0,181,6):
        px=cx+rad*math.cos(math.radians(k)); py=cy-rad*math.sin(math.radians(k)); d.ellipse([px-3,py-3,px+3,py+3],fill=(150,150,150))
    d.rectangle([R.M,gy,W-R.M,gy+8],fill=fg)
    night=(i==2)
    d.rectangle([bx0,by0,bx1,gy],fill=(40,40,40) if night else INK)
    for r in range(6):
        for c in range(4):
            x=bx0+40+c*82; y=by0+40+r*72
            lit=night and (lt>0.4+0.05*((r*4+c)%7))
            d.rectangle([x,y,x+50,y+42],fill=AMB if lit else (CREAM if not night else (70,70,70)))
    # side labels
    f=I("Bold",30)
    d.text((R.M,gy+30),"EAST",font=f,fill=fg); b=ink(d,"WEST",f); d.text((W-R.M-b[2],gy+30),"WEST",font=f,fill=fg)
    # sun on arc
    if i==0: a=lerp(170,135,ease(lt/2.5))
    elif i==1: a=lerp(45,20,ease(lt/2.5))
    else: a=lerp(8,-12,ease(lt/2.0))
    sx=cx+rad*math.cos(math.radians(a)); sy=cy-rad*math.sin(math.radians(a))
    if sy<gy-10: d.ellipse([sx-55,sy-55,sx+55,sy+55],fill=RED)
def frame(t):
    if t<1.5:
        im,d=new(INK); stack_center(d,[("DON'T SHOOT",None),("AT NOON.",None)],[CREAM,RED],punch(t))
    elif t<3.3:
        im,d=new(CREAM); lt=t-1.5; stack_center(d,[("WORK TO",None),("THE SUN.",None)],[INK,RED],punch(lt))
    elif t<13.8:
        i=min(2,int((t-3.3)//3.5)); lt=(t-3.3)-i*3.5
        h,s,_,bg,fg=SCN[i]; im,d=new(bg)
        y=stack_center(d,[(h,None)],[fg if i<2 else CREAM],punch(lt,0.2,0.1)*0.75,yoff=-420)
        sub(d,s.upper(),y+24,RED,44)
        scene(im,d,i,lt,fg)
    elif t<16.0:
        im,d=new(RED); lt=t-13.8; stack_center(d,[("DELHI WINTER?",None),("CHECK THE HAZE",None),("BEFORE EXTERIORS.",None)],[CREAM,INK,INK],punch(lt))
    else:
        im,d=new(CREAM); lt=t-16.0
        k=ease(lt/0.4); m=mark(int(lerp(220,400,k))); im.paste(m,((W-m.size[0])//2,260),m)
        d=ImageDraw.Draw(im)
        y=stack_center(d,[("PROPERTY & HOTEL FILMS",None)],[INK],punch(lt,0.2,0.08)*0.8,yoff=200)
        d.rectangle([R.M,y+60,W-R.M,y+200],fill=RED); f=I("Bold",58); l="DM us  ·  +91 98738 77010"; b=ink(d,l,f); d.text(((W-b[2])//2,y+130-b[3]//2-4),l,font=f,fill=CREAM)
        sub(d,"Peak Perspective Productions LLP",y+250,INK,32)
    return im
out="/home/claude/ppp-studio/media/reels/property-sun-v1/"; os.makedirs(out,exist_ok=True)
cmd=["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i","/home/claude/ppp-studio/brand-kit/out/beat3.wav","-c:v","libx264","-pix_fmt","yuv420p","-crf","18","-preset","medium","-c:a","aac","-b:a","192k","-t",str(DUR),"-movflags","+faststart",out+"reel.mp4"]
p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
for n in range(int(DUR*FPS)): p.stdin.write(frame(n/FPS).tobytes())
p.stdin.close(); p.wait()
for i,tt in enumerate([0.6,2.4,4.5,6.5,8.5,12.5,15.0,18.0]): frame(tt).resize((270,480)).save(f"/tmp/claude-0/rf_{i}.png")
from PIL import Image
s=Image.new("RGB",(270*4,480*2))
for i in range(8): s.paste(Image.open(f"/tmp/claude-0/rf_{i}.png"),((i%4)*270,(i//4)*480))
s.save("/tmp/claude-0/reel_sheet.png"); print("reel ok")
