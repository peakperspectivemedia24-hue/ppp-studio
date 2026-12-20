import sys,subprocess,os
sys.path.insert(0,"/home/claude/ppp-studio/brand-kit")
import reel3 as R
from brand import *
from PIL import Image
W,H,FPS=1080,1920,30
new,stack_center,punch=R.new,R.stack_center,R.punch
def sub(d,t,y,fill,size=46):
    f=I("Bold",size); b=ink(d,t,f); d.text(((W-b[2])//2,y),t,font=f,fill=fill)
def make(slug,open1,open2,count,countsub,steps,step_len,close,endhead,dur):
    t_steps=5.0; t_close=t_steps+len(steps)*step_len; t_end=t_close+2.0
    def frame(t):
        if t<1.2:
            im,d=new(INK); stack_center(d,[(x,None) for x in open1],[CREAM,RED],punch(t))
        elif t<3.2:
            im,d=new(CREAM); lt=t-1.2; stack_center(d,[(x,None) for x in open2],[INK,RED],punch(lt)*0.8)
        elif t<t_steps:
            im,d=new(RED); lt=t-3.2; y=stack_center(d,[(count,None)],[CREAM],punch(lt,0.2,0.2)*0.55,yoff=-80); sub(d,countsub,y+30,CREAM,52)
        elif t<t_close:
            i=int((t-t_steps)//step_len); lt=(t-t_steps)-i*step_len
            bg,fg,ac=[(INK,CREAM,RED),(CREAM,INK,RED)][i%2]
            im,d=new(bg); h,s=steps[i]
            f=A(260); b=ink(d,f"0{i+1}",f); d.text(((W-b[2])//2-b[0],330),f"0{i+1}",font=f,fill=ac)
            y=stack_center(d,[(h,None)],[fg],punch(lt,0.2,0.12),yoff=60)
            if lt>0.4: sub(d,s,y+40,fg,42)
            d.rectangle([R.M,H-260,R.M+int((W-2*R.M)*min(1,lt/step_len)),H-248],fill=ac)
        elif t<t_end:
            im,d=new(CREAM); lt=t-t_close; stack_center(d,[(x,None) for x in close],[INK,RED],punch(lt))
        else:
            im,d=new(CREAM); lt=t-t_end
            k=ease(lt/0.4); m=mark(int(lerp(220,400,k))); im.paste(m,((W-m.size[0])//2,260),m)
            d=ImageDraw.Draw(im)
            y=stack_center(d,[(endhead,None)],[INK],punch(lt,0.2,0.08)*0.8,yoff=200)
            d.rectangle([R.M,y+60,W-R.M,y+200],fill=RED); f=I("Bold",58); l="DM us  ·  +91 98738 77010"; b=ink(d,l,f); d.text(((W-b[2])//2,y+130-b[3]//2-4),l,font=f,fill=CREAM)
            sub(d,"Peak Perspective Productions LLP",y+250,INK,32)
        return im
    out=f"/home/claude/ppp-studio/media/reels/{slug}/"; os.makedirs(out,exist_ok=True)
    cmd=["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-stream_loop","-1","-i","/home/claude/ppp-studio/brand-kit/out/beat3.wav","-c:v","libx264","-pix_fmt","yuv420p","-crf","18","-preset","medium","-c:a","aac","-b:a","192k","-t",str(dur),"-movflags","+faststart",out+"reel.mp4"]
    p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    for n in range(int(dur*FPS)): p.stdin.write(frame(n/FPS).tobytes())
    p.stdin.close(); p.wait()
    ts=[0.6,2.2,4.0]+[t_steps+i*step_len+step_len*0.7 for i in range(len(steps))]+[t_close+1.0,dur-0.5]
    s=Image.new("RGB",(216*len(ts),384))
    for i,tt in enumerate(ts): s.paste(frame(tt).resize((216,384)),(i*216,0))
    s.save(f"/tmp/claude-0/reel_{slug}.png")
make("founder-video-audit-v1",["OPEN YOUR","WEBSITE VIDEO."],["STILL SENDING","IT TO BUYERS?"],"4","CHECKS BEFORE 2027",
 [("WHAT YOU SELL","does it show today's range?"),("WHO HAS LEFT","is anyone in it gone now?"),("ON MUTE","does it work with no sound?"),("ONE NEXT STEP","is there one clear action?")],
 2.5,["TWO NOs?","FIX THE EDIT."],"WEBSITE VIDEO",20.0)
make("one-shoot-day-v1",["A SHOOT DAY","IS NOT"],["8 HOURS","OF FILMING."],"5","STAGES OF A REAL SHOOT DAY",
 [("RECCE & SETUP","find the light, build the set"),("FIRST SHOT","the hardest one, while fresh"),("CHECK FOOTAGE","on a monitor, not a phone"),("BEST LIGHT","save the sun for the shot"),("COPY & BACKUP","two drives before we leave")],
 2.0,["ONE DAY.","DONE PROPERLY."],"PLAN YOUR SHOOT",20.0)
print("reels ok")
