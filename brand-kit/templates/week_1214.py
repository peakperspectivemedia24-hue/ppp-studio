import sys,os,subprocess
sys.path.insert(0,"/home/claude/ppp-studio/brand-kit")
from brand import *
R="/home/claude/ppp-studio/"
W,H=1080,1350; M=80; CW=W-2*M
GREY=(95,95,95)
def canvas(bg): im=Image.new("RGB",(W,H),bg); return im,ImageDraw.Draw(im)
def footer(im,d,n,N,fg):
    m=mark(54) if fg==INK else tile(60); im.paste(m,(M,H-M-m.size[1]),m)
    d.text((M+m.size[0]+22,H-M-36),"Peak Perspective Productions LLP",font=I("Bold",24),fill=fg)
    if N:
        t=f"{n}/{N}"; d.text((W-M-ink(d,t,I("Bold",24))[2],H-M-36),t,font=I("Bold",24),fill=fg)
def lines(d,ls,y,fill,size=None,gap=20):
    for t in ls:
        sz=min(size,fit_size(d,t,CW)) if size else None
        th,s=anton_line(d,t,M,y,CW,fill,size=sz); y+=th+gap
    return y
def para(d,txt,y,f,fill,maxw=CW,lh=1.4):
    for l in wrap(d,txt,f,maxw): d.text((M,y),l,font=f,fill=fill); y+=int(f.size*lh)
    return y
def carousel(slug,cover,items,cta,kicker):
    out=R+f"media/carousels/{slug}/"; os.makedirs(out,exist_ok=True); N=len(items)+2; imgs=[]
    im,d=canvas(CREAM)
    d.text((M,M+10),kicker,font=I("Bold",34),fill=RED)
    y=lines(d,cover[0],M+150,INK,size=cover[2])
    d.rectangle([M,y+30,M+180,y+44],fill=RED)
    para(d,cover[1],y+90,I("Bold",42),INK)
    footer(im,d,1,N,INK); imgs.append(im)
    themes=[(RED,CREAM,INK),(INK,CREAM,RED),(CREAM,INK,RED),(INK,CREAM,RED)]
    for i,(head,body) in enumerate(items):
        bg,fg,ac=themes[i%4]; im,d=canvas(bg)
        th,_=anton_line(d,f"0{i+1}",M-6,M+20,400,ac if bg!=RED else INK,size=260)
        y=lines(d,head,M+20+th+70,fg,size=150)
        para(d,body,y+40,I("Medium",40),fg if bg==RED else (fg if bg==INK else GREY))
        footer(im,d,i+2,N,fg); imgs.append(im)
    im,d=canvas(RED)
    t=tile(230); im.paste(t,(M,M+10),t)
    y=lines(d,cta,M+300,CREAM,size=150,gap=24)
    d.rectangle([M,y+50,W-M,y+50+160],fill=INK)
    s="DM us  ·  +91 98738 77010"; f=I("Bold",50); b=ink(d,s,f)
    d.text(((W-b[2])//2,y+50+80-b[3]//2-6),s,font=f,fill=CREAM)
    footer(im,d,N,N,CREAM); imgs.append(im)
    for k,im in enumerate(imgs): im.save(out+f"slide_{k+1}.jpg",quality=92)
    imgs[0].save(out+f"{slug.rsplit('-v',1)[0]}-carousel.pdf",save_all=True,append_images=imgs[1:],resolution=150)
    sheet=Image.new("RGB",(360*3,450*((N+2)//3)),INK)
    for k,im in enumerate(imgs): sheet.paste(im.resize((360,450)),((k%3)*360,(k//3)*450))
    sheet.save(f"/tmp/claude-0/sheet_{slug}.png")
os.makedirs("/tmp/claude-0",exist_ok=True)
os.makedirs("/tmp/claude-0",exist_ok=True)
carousel("restaurant-six-dishes-v1",(["YOUR MENU","HAS 60 DISHES.","FILM SIX."],"Most restaurant videos try to show everything and end up showing nothing.",150),
 [(["THE ONE","PEOPLE ORDER."],"Your best-seller. It's what new guests will order first, so show it first."),
  (["THE ONE","WITH MARGIN."],"The dish you'd love to sell more of. Give it the camera time."),
  (["THE ONE","THAT MOVES."],"Steam, a pour, a flame. Movement is what stops the scroll."),
  (["THE ONE ONLY","YOU HAVE."],"Your signature. The reason to come to you and not the place next door."),
  (["TWO FOR","THE TABLE."],"A sharing platter and a drink. They show the evening, not just the plate.")],
 ["SIX DISHES.","ONE SHOOT."],"For restaurants & cafes")
carousel("marketing-references-v1",(["\"MAKE IT","LIKE THIS\"","IS NOT A BRIEF."],"Here's how to send references that actually help.",150),
 [(["SEND THREE,","NOT ONE."],"One reference gets copied. Three show us the pattern you're after."),
  (["SAY WHAT","YOU LIKE."],"The pace, the colour, the voice, the music. Name it in each one."),
  (["SAY WHAT","YOU DON'T."],"What to avoid saves an edit round before the shoot even starts."),
  (["NAME THE","VIEWER."],"A buyer, a recruit, an investor. The same film doesn't work for all three.")],
 ["SEND US","YOUR THREE."],"For marketing & brand teams")
carousel("shoot-day-before-v1",(["THE SHOOT","STARTS THE","DAY BEFORE."],"What a well-run shoot has in place before the camera rolls.",160),
 [(["THE","RECCE."],"Visit at the hour you'll shoot. The light at 4 pm isn't the light at 10 am."),
  (["THE CALL","SHEET."],"One page: who, where, when, what we shoot first, and who to call."),
  (["THE","BACKUPS."],"Spare cards and batteries, and a second audio recording running."),
  (["THE","WRAP."],"Footage copied to two drives before anyone leaves the location.")],
 ["PLAN YOUR","SHOOT WITH US."],"For brands & marketing teams")
print("ok")
