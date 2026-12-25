"""Reddallya / Living Source. Original procedural artwork. Python 3 + Pillow.
Uses local system fonts; no font files bundled. Run: python tools/render.py
"""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import math, os
ROOT=Path(__file__).resolve().parents[1]; AS=ROOT/'assets'; AS.mkdir(exist_ok=True)
BG='#100b16'; INK='#f8eaf5'; PINK='#ee319e'; VIOLET='#a967e7'; MUTED='#ba9cbf'; DARK='#38243e'; PAPER='#f6e8f0'
FONT_DIR=Path(os.environ.get('REDDALLYA_FONT_DIR','/usr/share/fonts/opentype/inter'))
MONO='/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
SERIF='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf'
def font(size,style='Regular'):
    path=FONT_DIR/('InterDisplay-'+style+'.otf')
    try:return ImageFont.truetype(str(path),size)
    except OSError:return ImageFont.truetype('DejaVuSans.ttf',size)
def mono(size):
    try:return ImageFont.truetype(MONO,size)
    except OSError:return font(size)
def serif(size):
    try:return ImageFont.truetype(SERIF,size)
    except OSError:return font(size)
def tx(d, xy, text, size=20, fill=INK, style='Regular', anchor=None):d.text(xy,text,font=font(size,style),fill=fill,anchor=anchor)
def micro(d,xy,t,fill=MUTED,size=13):d.text(xy,t,font=mono(size),fill=fill)
def mix(a,b,t):
    a=tuple(bytes.fromhex(a[1:])); b=tuple(bytes.fromhex(b[1:])); return tuple(round(x+(y-x)*t) for x,y in zip(a,b))
def stamp(d,x,y,txt):
    d.line((x,y,x+19,y),fill=PINK,width=3);micro(d,(x+27,y-8),txt,INK)
def frame_hero(t):
    im=Image.new('RGB',(960,510),BG);d=ImageDraw.Draw(im)
    d.rectangle((0,0,959,11),fill=PINK);d.line((32,52,928,52),fill=DARK,width=1)
    micro(d,(35,26),'R / D     PERSONAL TECHNOLOGY PRACTICE',INK,13);micro(d,(774,26),'ARGENTINA · 001',MUTED,13)
    # The mark is a phyllotactic graph: each petal is a curved edge between nodes.
    cx,cy=715,262; n=105; phi=math.pi*(3-math.sqrt(5)); pts=[]
    for k in range(n):
        r=12+150*math.sqrt(k/(n-1)); a=k*phi + .12*math.sin(2*math.pi*t)
        r*=1+.035*math.sin(2*math.pi*t+ k*.08)
        pts.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    for k in range(13,n):
        x,y=pts[k]; u,v=pts[k-13]; a=k*phi; w=.5+.5*math.sin(2*math.pi*t-k*.09)
        vx,vy=x-u,y-v; ll=math.hypot(vx,vy) or 1; bend=18+7*math.sin(k*.32)
        nx,ny=-vy/ll*bend,vx/ll*bend
        poly=[]
        for j in range(19):
            q=j/18; bulge=math.sin(math.pi*q); poly.append((u+vx*q+nx*bulge,v+vy*q+ny*bulge))
        for j in range(18,-1,-1):
            q=j/18; bulge=math.sin(math.pi*q);poly.append((u+vx*q-nx*bulge*.48,v+vy*q-ny*bulge*.48))
        color=mix('#442249',PINK if k%3 else VIOLET,.24+.65*w)
        d.polygon(poly,fill=mix(BG,'#72335f',.17+.35*w));d.line(poly+[poly[0]],fill=color,width=1)
    for k,(x,y) in enumerate(pts):
        w=.5+.5*math.sin(2*math.pi*t-k*.09); rr=2 if k%7 else 3
        d.ellipse((x-rr,y-rr,x+rr,y+rr),fill=mix('#705375',INK,w*.85))
    # Animated data packet follows the golden-angle sequence.
    j=int(t*n)%n; x,y=pts[j];d.ellipse((x-5,y-5,x+5,y+5),outline=INK,width=2)
    d.line((cx,70,cx,83),fill=MUTED);d.line((cx,441,cx,454),fill=MUTED)
    d.line((508,cy,522,cy),fill=MUTED);d.line((910,cy,924,cy),fill=MUTED)
    micro(d,(547,75),'FIG. 01  /  PHYLLOTAXIS GRAPH',MUTED,12)
    micro(d,(550,451),'105 NODES · GOLDEN ANGLE · CONTINUOUS LOOP',MUTED,10)
    tx(d,(32,79),'reddallya',83,INK,'Bold');tx(d,(37,169),'María Pía Navarro Salas',26,INK,'Medium')
    d.line((36,211,473,211),fill=DARK,width=1)
    tx(d,(36,231),'Curiosity,',51,INK,'Medium');d.text((36,284),'compiled.',font=serif(50),fill=PINK)
    tx(d,(38,368),'Software development / QA',20,INK,'Medium');tx(d,(38,397),'Cybersecurity / applied AI',20,INK,'Medium')
    d.line((36,453,473,453),fill=DARK,width=1)
    micro(d,(37,472),'BUILD  /  BREAK SAFELY  /  UNDERSTAND',VIOLET,13)
    return im

def frame_trace(t):
    im=Image.new('RGB',(960,300),BG);d=ImageDraw.Draw(im)
    micro(d,(30,24),'FIG. 02   /   THE ENGINEERING LOOP',MUTED,14)
    tx(d,(30,47),'One system. Four perspectives.',32,INK,'Medium')
    # Continuous folded ribbon, with a moving data packet. The sequence is conceptual.
    pts=[(65,140),(225,140),(225,185),(390,185),(390,140),(555,140),(555,185),(720,185),(720,140),(885,140)]
    d.line(pts,fill=DARK,width=12,joint='curve');d.line(pts,fill=VIOLET,width=2,joint='curve')
    lens=[math.dist(a,b) for a,b in zip(pts,pts[1:])]; L=sum(lens)
    for phase in [0,.33,.66]:
        s=((t+phase)%1)*L
        for a,b,l in zip(pts,pts[1:],lens):
            if s<=l:
                q=s/l;x=a[0]+(b[0]-a[0])*q;y=a[1]+(b[1]-a[1])*q;d.ellipse((x-6,y-6,x+6,y+6),fill=PINK);break
            s-=l
    labels=[(65,'01','BUILD','Architecture'),(285,'02','VERIFY','QA & evidence'),(505,'03','PROTECT','Security by design'),(725,'04','EVOLVE','Automation')]
    for x,num,title,sub in labels:
        micro(d,(x,105),num,PINK,14);tx(d,(x,214),title,25,INK,'Bold');tx(d,(x,247),sub,15,MUTED)
    return im

def security():
    im=Image.new('RGB',(960,420),BG);d=ImageDraw.Draw(im)
    micro(d,(32,24),'FIG. 03  /  SECURITY LEARNING MAP',MUTED,14)
    tx(d,(32,50),'Think in trust boundaries.',37,INK,'Medium')
    # A bespoke architectural cross-section, not a competence score.
    layers=[('01','SYSTEMS','Linux · networking · protocols'),('02','APPLICATION','Web / API security · authentication'),('03','ASSURANCE','Threat modeling · validation · testing'),('04','DEFENSE','Monitoring · incident response · forensics')]
    for i,(n,h,s) in enumerate(layers):
        y=119+i*66; xx=34+i*19; color=[VIOLET,'#bc6bdc','#d252b8',PINK][i]
        d.line((xx,y,915,y),fill=DARK,width=1);d.rectangle((xx,y+12,xx+4,y+50),fill=color)
        micro(d,(xx+17,y+16),n,color,15);tx(d,(xx+65,y+9),h,21,INK,'Bold');tx(d,(xx+65,y+34),s,17,MUTED)
        d.line((875,y+18,915,y+18),fill=color,width=2)
    micro(d,(32,392),'STUDY + AUTHORIZED LABS  /  NO CLAIM OF CERTIFICATION',MUTED,12)
    return im

def save_loop(name,fn,n=48):
    frames=[fn(i/n).quantize(colors=96,method=Image.Quantize.MEDIANCUT) for i in range(n)]
    frames[0].save(AS/f'{name}.gif',save_all=True,append_images=frames[1:],duration=120,loop=0,optimize=True,disposal=2)
    fn(0).save(AS/f'{name}.png',optimize=True)
if __name__=='__main__':
    save_loop('living-source',frame_hero);save_loop('engineering-loop',frame_trace);security().save(AS/'security-map.png',optimize=True)
