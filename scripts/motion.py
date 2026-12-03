"""Generate deterministic, looping raster GIFs; GitHub need not support SVG animation."""
import math, random, io, re, hashlib, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageOps
import cairosvg
A=Path(__file__).resolve().parents[1]/'assets'; ROOT=A.parent
N=24

def raster(svg):
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(),output_width=900))).convert('RGB')

def make(name,base,kind='card',svg=None):
    w,h=base.size; frames=[]; rng=random.Random(42)
    stars=[(rng.random()*w,rng.random()*h,rng.random()*6.28) for _ in range(24)]
    for i in range(N):
        phase=2*math.pi*i/N; f=base.copy()
        if kind in ('hero','portrait'):
            scale=1.025+.018*(1-math.cos(phase)); sw,sh=round(w*scale),round(h*scale)
            im=base.resize((sw,sh),Image.Resampling.LANCZOS)
            x=round((sw-w)/2+math.sin(phase)*min(5,(sw-w)/2)); y=round((sh-h)/2+math.cos(phase)*min(4,(sh-h)/2)); f=im.crop((x,y,x+w,y+h))
        elif kind=='identity' and svg:
            angle=3.5*math.sin(phase); temp=svg.replace('id="identityCard"',f'id="identityCard" transform="rotate({angle:.3f} 140 76)"'); f=raster(temp)
        overlay=Image.new('RGBA',(w,h)); d=ImageDraw.Draw(overlay)
        # Moving luminous perimeter, softly pulsing particles and scanning line.
        pos=int((w-55)*i/N)+15
        d.rounded_rectangle((3,3,w-4,h-4),radius=16,outline=(255,109,141,int(90+55*(1+math.sin(phase)))),width=2)
        d.line((pos,4,min(w-10,pos+46),4),fill=(255,192,180,240),width=3)
        for x,y,p in stars:
            xx=(x+14*math.sin(phase+p))%w; yy=(y+8*math.cos(phase+p))%h
            if kind not in ('hero','portrait') and 65<yy<h-22 and 25<xx<w-25:continue
            a=int(30+90*(1+math.sin(phase+p))/2); rad=1.2+0.8*(1+math.sin(phase+p))/2
            d.ellipse((xx-rad,yy-rad,xx+rad,yy+rad),fill=(255,150,175,a))
        if kind == 'skills':
            j=i//2%12; x=235+(j%3)*210; y=87+(j//3)*40
            d.rounded_rectangle((x,y,x+195,y+33),radius=7,outline=(255,190,175,210),width=2)
        if kind == 'analytics' and svg and 'Language data pending' not in svg:
            a=int(40+80*(1+math.sin(phase))/2)
            d.arc((58,133,212,287),start=i*15,end=i*15+45,fill=(255,170,170,a+80),width=3)
        if kind == 'contribution' and svg and 'Contribution data not available' not in svg:
            x=45+int((w-100)*i/N); d.line((x,100,x,300),fill=(255,130,180,42),width=2)
        if kind in ('hero','portrait'):
            y=int((h-15)*i/N)+5; d.line((12,y,w-12,y),fill=(248,147,185,22),width=2)
        else:
            # clearly visible progress-light strip, away from data and labels
            d.line((25,h-12,w-25,h-12),fill=(94,48,83,110),width=2)
            start=25+int((w-95)*(1+math.sin(phase))/2); d.line((start,h-12,start+45,h-12),fill=(255,139,155,235),width=3)
        f=Image.alpha_composite(f.convert('RGBA'),overlay).convert('RGB')
        frames.append(f)
    # shared palette reduces flicker and filesize
    thumb=Image.new('RGB',(w,h*4));
    for j in range(4):thumb.paste(frames[j*6],(0,j*h))
    palette=thumb.quantize(colors=256,method=Image.Quantize.MEDIANCUT)
    frames=[f.quantize(palette=palette,dither=Image.Dither.NONE) for f in frames]
    frames[0].save(A/name,save_all=True,append_images=frames[1:],duration=90,loop=0,optimize=True,disposal=1)
    print(name,len(frames),(A/name).stat().st_size)

pairs=[('hero','victory-hero.gif','hero'),('ninja-way','about-motion.gif','card'),('jutsu-stack','skills-motion.gif','skills'),('ninja-id','identity-motion.gif','identity'),('analytics','analytics-motion.gif','analytics'),('contribution-village','contribution-motion.gif','contribution'),('connect','connect-motion.gif','card')]
for src,out,kind in pairs:
    if '--live-only' in sys.argv and src not in ('ninja-id','analytics','contribution-village'):continue
    if src == 'hero' and (A/out).exists(): continue
    svg=(A/(src+'.svg')).read_text(encoding='utf-8-sig');make(out,raster(svg),kind,svg)
if '--live-only' not in sys.argv and not (A/'victory-motion.gif').exists():
    portrait=ImageOps.fit(Image.open(A/'victory-portrait.jpg').convert('RGB'),(280,350));make('victory-motion.gif',portrait,'portrait')
# URL changes when content changes, avoiding stale profile image cache.
p=ROOT/'README.md'; s=p.read_text(encoding='utf-8-sig')
for f in A.glob('*motion.gif'):
    v=hashlib.sha256(f.read_bytes()).hexdigest()[:12];s=re.sub(r'(assets/'+re.escape(f.name)+r')(?:\?v=[a-f0-9]+)?',lambda m:m.group(1)+'?v='+v,s)
f=A/'victory-hero.gif'
if f.exists():
    v=hashlib.sha256(f.read_bytes()).hexdigest()[:12];s=re.sub(r'(assets/victory-hero\.gif)(?:\?v=[a-f0-9]+)?',lambda m:m.group(1)+'?v='+v,s)
p.write_text(s,encoding='utf-8')
