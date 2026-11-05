"""Render an original, silent editorial-network loop. Requires Pillow and FFmpeg."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, subprocess
ROOT = Path(__file__).resolve().parent.parent
W, H, FPS, SECONDS = 1280, 720, 24, 10
OUT = ROOT / 'assets/video/founder-editorial-network-20261105.mp4'
POSTER = ROOT / 'assets/photos/founder-editorial-network-poster-20261105.jpg'
FONT = ROOT / 'assets/fonts/InstrumentSans-Medium.ttf'
font = ImageFont.truetype(str(FONT), 13)
small = ImageFont.truetype(str(FONT), 10)
bold = ImageFont.truetype(str(ROOT / 'assets/fonts/SpaceGrotesk-Bold.ttf'), 19)
# Original layout. No reference artwork, stock material or external assets are used.
nodes = [(-430,-170,90),(-160,-230,110),(170,-200,80),(430,-100,130),(-370,90,130),(-70,30,190),(240,80,150),(470,190,70),(-160,260,90),(130,300,100)]
edges = [(0,1),(1,2),(2,3),(0,4),(1,5),(2,5),(3,6),(4,5),(5,6),(6,7),(4,8),(5,8),(5,9),(6,9),(8,9)]

def render(frame):
    phase = frame / (FPS * SECONDS) * 2 * math.pi
    im = Image.new('RGB', (W,H), '#edf3fc')
    d = ImageDraw.Draw(im)
    drift_x, drift_y = 14*math.sin(phase), 9*math.cos(phase)
    def project(x,y,z=0):
        return (W*.57 + (x-y)*.78 + drift_x, H*.48+(x+y)*.29-z+drift_y)
    # Perspective grid and moving ink signals connect the editorial work.
    for n in range(-800,1000,85):
        d.line([project(n,-750),project(n,850)],fill='#dbe5f3',width=1)
        d.line([project(-800,n),project(900,n)],fill='#dbe5f3',width=1)
    for k,(a,b) in enumerate(edges):
        ax,ay,_=nodes[a];bx,by,_=nodes[b]
        p,q=project(ax,ay),project(bx,by)
        d.line([p,q],fill='#b6c9e6',width=2)
        u=(frame/(FPS*SECONDS)+k*.117)%1
        x,y=p[0]+(q[0]-p[0])*u,p[1]+(q[1]-p[1])*u
        d.ellipse((x-3,y-3,x+3,y+3),fill='#5e92df')
    for i,(x,y,height) in sorted(enumerate(nodes),key=lambda t:t[1][0]+t[1][1]):
        lift=height+6*math.sin(phase+i*.7)
        # Extruded paper stacks resemble an isometric editorial landscape.
        a,b,c,e=[project(x+dx,y+dy) for dx,dy in [(-64,-44),(64,-44),(64,44),(-64,44)]]
        at,bt,ct,et=[(p[0],p[1]-lift) for p in [a,b,c,e]]
        d.polygon([a,b,c,e],fill='#d2deef')
        d.polygon([bt,ct,c,b],fill='#c0d3ee')
        d.polygon([et,ct,c,e],fill='#d7e4f6')
        d.polygon([at,bt,ct,et],fill='#fbfdff',outline='#a9c1e3')
        for dz in [10,17,24]:
            d.line([(et[0],et[1]+dz),(ct[0],ct[1]+dz)],fill='#b3c8e7',width=1)
        # A short blue title and three body lines across the paper's top plane.
        for row,length in enumerate([75,95,82,55]):
            p1=project(x-45,y-23+row*13,lift+1)
            p2=project(x-45+length,y-23+row*13,lift+1)
            d.line([p1,p2],fill='#75a3e5' if row==0 else '#d1ddef',width=4 if row==0 else 2)
        if i in [1,5,6]:
            px,py=project(x,y,lift+22)
            d.ellipse((px-4,py-4,px+4,py+4),fill='#2563eb')
    # Floating glass-like UI panels add depth; copy is illustrative, never metrics.
    def panel(x,y,w,h,title,lines):
        x+=7*math.sin(phase+x*.01);y+=5*math.cos(phase+y*.01)
        shadow=Image.new('RGBA',(W,H));sd=ImageDraw.Draw(shadow)
        sd.rounded_rectangle((x+4,y+10,x+w+4,y+h+10),12,fill=(45,78,128,26))
        im.paste(shadow.filter(ImageFilter.GaussianBlur(10)),(0,0),shadow.filter(ImageFilter.GaussianBlur(10)))
        dd=ImageDraw.Draw(im)
        dd.rounded_rectangle((x,y,x+w,y+h),12,fill='#f9fcff',outline='#bbcee8',width=1)
        dd.rounded_rectangle((x+13,y+14,x+18,y+19),2,fill='#2563eb')
        dd.text((x+27,y+9),title,font=font,fill='#385d90')
        for j,line in enumerate(lines):
            dd.text((x+15,y+40+j*22),line,font=small,fill='#7088aa')
            dd.line((x+w-65,y+47+j*22,x+w-18,y+47+j*22),fill='#c6d7ee',width=3)
    panel(815,78,260,132,'Founder Voice',['Ideas & perspective','Research & writing','Review & approval'])
    panel(875,455,270,146,'Your next post',['A stronger opening','Your experience, clearly told','Your approval before publication'])
    return im

if __name__ == '__main__':
    OUT.parent.mkdir(parents=True,exist_ok=True)
    process=subprocess.Popen(['ffmpeg','-y','-f','rawvideo','-vcodec','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','medium','-crf','28','-pix_fmt','yuv420p','-movflags','+faststart',str(OUT)],stdin=subprocess.PIPE,stderr=subprocess.PIPE)
    try:
        for frame in range(FPS*SECONDS):
            image=render(frame)
            if frame==0:image.save(POSTER,quality=88,optimize=True)
            process.stdin.write(image.tobytes())
        process.stdin.close()
        error=process.stderr.read().decode()
        if process.wait():raise RuntimeError(error)
    except BaseException:
        process.kill();raise
    print(f'{OUT.name}: {OUT.stat().st_size:,} bytes; {SECONDS}s, {W}x{H}, {FPS}fps, silent')
