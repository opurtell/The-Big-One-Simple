# Generates the Simple app icons (Matt's circle layout in amiodarone purple + a "SIMPLE" pill) into public/.
# Usage: python3 scripts/make-icons.py public   (needs Pillow and DejaVu Sans Bold)
import sys
from PIL import Image, ImageDraw, ImageFont
BG=(168,85,247,255)  # Tailwind purple-500: the amiodarone tile purple at icon strength
WHITE=(255,255,255,255)
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
S=2048  # draw big, downsample
def draw(maskable=False, bg_white=False):
    im=Image.new('RGBA',(S,S),(255,255,255,255) if bg_white else (0,0,0,0))
    d=ImageDraw.Draw(im)
    c=S/2
    if maskable:
        d.rectangle([0,0,S,S],fill=BG); scale=0.80  # content inside 80% safe zone
    else:
        r=S*231/512; d.ellipse([c-r,c-r,c+r,c+r],fill=BG); scale=1.0
    k=S*scale/512
    f=ImageFont.truetype(FONT,int(86*k))
    lines=['THE','BIG','ONE']; lh=90*k; top=c-170*k
    for i,t in enumerate(lines):
        d.text((c,top+i*lh),t,font=f,fill=WHITE,anchor='mt')
    # "SIMPLE" pill
    fs=ImageFont.truetype(FONT,int(36*k))
    pw,ph=250*k,60*k; py=c+116*k
    d.rounded_rectangle([c-pw/2,py,c+pw/2,py+ph],radius=ph/2,fill=WHITE)
    d.text((c,py+ph/2),'SIMPLE',font=fs,fill=BG,anchor='mm')
    return im
out=sys.argv[1]
def save(im,size,path,rgb=False):
    x=im.resize((size,size),Image.LANCZOS)
    if rgb: x=x.convert('RGB')
    x.save(path)
a=draw(); m=draw(maskable=True); w=draw(bg_white=True)
save(a,512,f'{out}/pwa-512x512.png'); save(a,192,f'{out}/pwa-192x192.png')
save(m,512,f'{out}/maskable-icon-512x512.png')
save(m,180,f'{out}/apple-touch-icon.png',rgb=True)
a.resize((256,256),Image.LANCZOS).save(f'{out}/favicon.ico',sizes=[(16,16),(32,32),(48,48),(64,64)])
