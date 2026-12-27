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
carousel("hotel-property-arrival-v1",(["FILM THE","ARRIVAL,","NOT THE","LOBBY."],"Five shots we plan for a hotel or property film.",165),
 [(["THE","ARRIVAL."],"Gate to front desk in one walk, filmed at the hour guests really come in."),
  (["THE","MORNING."],"Curtains, first light, breakfast being set. It's the part people picture themselves in."),
  (["THE","SOUND."],"Water, birds, a quiet corridor. Record it on the day, don't add it later."),
  (["ONE REAL","PERSON."],"Someone who works there, doing the job they do every day."),
  (["THE","AREA."],"What's outside the gate. The road in, the market, the view.")],
 ["PLAN YOUR","PROPERTY FILM","WITH US."],"For hotels & real estate")
carousel("founder-2027-video-plan-v1",(["YOUR 2027","VIDEO PLAN","ON ONE","PAGE."],"Four films cover most small businesses. Shoot once, use all year.",165),
 [(["ONE MAIN","FILM."],"What you do, who it's for and why it matters. This is the one on your website."),
  (["ONE FOUNDER","FILM."],"Why you started, in your own words. People buy from people."),
  (["ONE PROOF","FILM."],"A real customer, a real project. Let them say it for you."),
  (["THE","CUT-DOWNS."],"Short vertical pieces from the same shoot, for Instagram and LinkedIn.")],
 ["PLAN YOUR","YEAR WITH US."],"For founders & small businesses")
carousel("marketing-launch-backwards-v1",(["WORK BACK","FROM THE","LAUNCH","DATE."],"Most video timelines start at the shoot. Start at the end.",165),
 [(["FIX THE","LAUNCH DAY."],"One date everyone agrees on. Everything else is counted back from it."),
  (["NAME THE","APPROVER."],"One person with the final yes. Not a group chat."),
  (["BLOCK","THE EDIT."],"Put editing and review days in the calendar before anything is shot."),
  (["BOOK","THE SHOOT."],"Now you know the latest day you can film."),
  (["WRITE","THE BRIEF."],"One sentence: who it's for, and what they should do after watching.")],
 ["START THE","BRIEF WITH US."],"For marketing heads")
print("ok")
