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
carousel("founder-quote-v1",(["YOUR VIDEO","QUOTE HAS","SIX LINES."],"Most founders only read the total. Here's what each line pays for.",170),
 [(["PRE-PRODUCTION","& SHOOT DAY."],"Script, recce and shot list first. Then the crew, camera and hours on set."),
  (["EDIT, ROUNDS,","MUSIC & VO."],"How many edit rounds are included, and whether music licence and voiceover are in or extra."),
  (["VERSIONS,","DELIVERY","& USAGE."],"16:9, 9:16 and cut-downs, subtitles, file formats, and where you're allowed to use it."),
  (["ASK FOR EACH","LINE IN","WRITING."],"The line that's missing is usually the one that turns up as an extra later.")],
 ["SEND US","YOUR BRIEF."],"For founders & small businesses")
carousel("exhibitor-after-show-v1",(["THE SHOW","ENDS FRIDAY.","THE CONTENT","SHOULDN'T."],"Exhibition videography is also about the days after.",150),
 [(["TONIGHT.","DAY 1."],"Tonight, send three short clips to your sales team. Day 1, post the recap."),
  (["DAY 2.","WEEK 1."],"Day 2, follow up leads with your product film. Week 1, cut the long film."),
  (["PLAN THE EDIT","BEFORE THE","HALL OPENS."],"Decide the cuts and deadlines first, so the crew shoots for them."),
  (["35+","COUNTRIES."],"We produced content for the Asian Fencing Championship at Bharat Mandapam.")],
 ["SHARE YOUR","SHOW DATES."],"For exhibitors & event organisers")
out=R+"media/single/startup-demo-15s-v1/"; os.makedirs(out,exist_ok=True)
im,d=canvas(INK)
d.text((M,M+10),"For startups & edtech",font=I("Bold",34),fill=RED)
y=lines(d,["ONE QUESTION.","FIFTEEN","SECONDS."],M+170,CREAM,size=190,gap=24)
d.rectangle([M,y+30,M+180,y+44],fill=RED)
para(d,"A product demo should answer what the product does for the user before it shows a login screen.",y+90,I("Bold",44),CREAM)
footer(im,d,0,0,CREAM); im.save(out+"image.jpg",quality=92); im.save("/tmp/claude-0/sheet_image.png")
print("ok")
