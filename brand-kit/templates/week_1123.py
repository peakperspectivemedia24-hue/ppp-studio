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
carousel("export-buyer-v1",(["YOUR BUYER","ABROAD ASKS","ONE THING."],"Can you deliver? A factory video should answer that in 60 seconds.",160),
 [(["SHOW THE","PROCESS."],"Not the building. The gate and the signboard tell an overseas buyer nothing."),
  (["FOUR SHOTS","THAT BUILD TRUST."],"Raw material in. The line running. A quality check on camera. Goods packed and loaded."),
  (["SHOOT ON A","WORKING DAY."],"A scrubbed, empty floor looks staged. Real work, real people, real output."),
  (["ONE SHOOT,","THREE CUTS."],"A website film, a 20-second clip for WhatsApp and a silent subtitled loop for the stall screen.")],
 ["SHOW BUYERS","HOW YOU","MAKE IT."],"For manufacturers & exporters")
carousel("ai-ad-films-v1",(["AI AD FILM.","WHERE IT HELPS.","WHERE IT DOESN'T."],"A straight answer from a team that shoots and generates.",150),
 [(["WHERE IT","HELPS."],"Stylised worlds, impossible shots, fast concept versions and no set build."),
  (["WHERE IT","DOESN'T."],"Your actual product, real people and the idea itself."),
  (["SHOOT WHAT'S","TRUE."],"Then generate what only has to be striking. That is our rule for every AI ad film."),
  (["BEFORE ANY","TOOL OPENS."],"Who is it for? What should they remember? What must stay real?")],
 ["AI AD FILMS,","IDEA TO","FINAL CUT."],"For brands & marketing teams")
out=R+"media/images/one-sentence-v1/"; os.makedirs(out,exist_ok=True)
im,d=canvas(CREAM)
d.text((M,M+10),"For founders & marketing teams",font=I("Bold",34),fill=RED)
y=lines(d,["ONE","SENTENCE."],M+170,INK,size=260,gap=24)
d.rectangle([M,y+30,M+180,y+44],fill=RED)
para(d,"If you can't say what the film is for in one sentence, you're not ready to shoot.",y+90,I("Bold",44),INK)
footer(im,d,0,0,INK); im.save(out+"image.jpg",quality=92); im.save("/tmp/claude-0/sheet_image.png")
print("ok")
