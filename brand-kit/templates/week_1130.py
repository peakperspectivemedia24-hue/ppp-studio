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
carousel("exhibitor-clean-shot-v1",(["YOUR STALL","HAS ONE","CLEAN SHOT."],"It happens before the hall doors open. Here's the order we shoot in.",170),
 [(["THE WIDE","SHOT."],"Before doors: the stall lit and empty. No bags on chairs, nobody in front of the product."),
  (["PRODUCT","CLOSE-UPS."],"Before the fingerprints. Every unit wiped, every label facing the lens."),
  (["YOUR PERSON","ON CAMERA."],"Founder or sales lead, while the hall is quiet and nothing drowns out the best line."),
  (["DOORS","OPEN."],"Now the visitors and demos, the energy of a full stall. Always with consent."),
  (["SEND YOUR CREW","THIS THE","DAY BEFORE."],"Hall and stall number, pass timings, who speaks on camera, products to feature.")],
 ["BOOK THE CREW","WHEN YOU BOOK","THE STALL."],"For exhibitors & event organisers")
carousel("fashion-colour-v1",(["YOUR MAROON","IS SHOWING","UP BROWN."],"Fix colour on the shoot, not after it.",170),
 [(["ONE KIND","OF LIGHT."],"Don't mix window light with warm bulbs. Pick one source and switch the rest off."),
  (["GREY CARD","FIRST."],"Shoot a grey card exactly where the garment will be, before every new setup."),
  (["MATCH IT","ON SET."],"Hold the garment next to a calibrated screen and compare. The rack is the reference."),
  (["TWO PHONES.","ONE SKU."],"Check the final on an iPhone and an Android, and name every file by SKU.")],
 ["SHOOT IT","TRUE TO","THE RACK."],"For fashion & apparel brands")
o=R+"media/carousels/fashion-colour-v1/"
im=Image.open(o+"slide_1.jpg"); d=ImageDraw.Draw(im)
for k,(c,l) in enumerate([((122,20,38),"ON THE RACK"),((112,62,44),"ON THEIR PHONE")]):
    x=M+k*(CW//2+10); d.rectangle([x,930,x+CW//2-10,1090],fill=c)
    d.text((x,1108),l,font=I("Bold",30),fill=INK)
im.save(o+"slide_1.jpg",quality=92)
ims=[Image.open(o+f"slide_{k}.jpg") for k in range(1,7)]
ims[0].save(o+"fashion-colour-carousel.pdf",save_all=True,append_images=ims[1:],resolution=150)
ims[0].save("/tmp/claude-0/fashion_cover.png")
print("carousels ok")
