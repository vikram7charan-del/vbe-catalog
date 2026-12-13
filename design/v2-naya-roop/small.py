import sys,os,subprocess
sys.path.insert(0,'/home/user/v2')
from arch import arch_path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
F=TTFont('/home/user/fonts/CG-700.ttf');GS=F.getGlyphSet();CM=F.getBestCmap();UPM=F['head'].unitsPerEm
def tp(t,size,cx,base,ls=1):
    sc=size/UPM;w=sum(GS[CM[ord(c)]].width*sc for c in t)+ls*(len(t)-1);x=cx-w/2;pen=SVGPathPen(GS)
    for c in t:
        g=CM[ord(c)];GS[g].draw(TransformPen(pen,(sc,0,0,-sc,x,base)));x+=GS[g].width*sc+ls
    return pen.getCommands()
NAVY='#0B1A33';CREAM='#F4EEE2';GOLD='#C9A24A'
ARCH=arch_path(14,106,72,10,138)
def mark(line,accent,text='VBE',fs=34,sw=8):
    return f'''<path d="{ARCH}" fill="none" stroke="{line}" stroke-width="{sw}"/><path d="M4 140H116" stroke="{line}" stroke-width="{sw}"/>
<path d="M60 -1l6 8-6 8-6-8z" fill="{accent}"/><path d="{tp(text,fs,60,118,1.5)}" fill="{line}"/>'''
def svg_mark(line,accent,**k):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -2 120 148">{mark(line,accent,**k)}</svg>'
def tile(size_units=120, text='VBE', fs=34, sw=8, pad=14, radius=22):
    # square navy tile with mark centred
    s=146+2*pad; vx=-pad-13; vy=-2-pad
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vx} {vy} {s} {s}"><rect x="{vx}" y="{vy}" width="{s}" height="{s}" rx="{radius}" fill="{NAVY}"/>{mark(CREAM,GOLD,text=text,fs=fs,sw=sw)}</svg>'
def fav16():
    # 16px: सादा भरा झरोखा (क्रीम) नेवी टाइल पर + सुनहरी बिंदी
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16"><rect width="16" height="16" rx="3" fill="{NAVY}"/><path d="M3.5 14V8.5A4.6 4.6 0 0 1 8 2.6A4.6 4.6 0 0 1 12.5 8.5V14Z" fill="{CREAM}"/><path d="M6.2 14V9.3A1.9 1.9 0 0 1 8 7.2A1.9 1.9 0 0 1 9.8 9.3V14Z" fill="{NAVY}"/><circle cx="8" cy="1.6" r="1.1" fill="{GOLD}"/></svg>'
def circle_dp():
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><circle cx="100" cy="100" r="100" fill="{NAVY}"/><g transform="translate(40 26)">{mark(CREAM,GOLD,sw=7)}</g></svg>'
out='/home/user/v2/small/'
files={'vbe-mark-simple-navy.svg':svg_mark(NAVY,GOLD),'vbe-mark-simple-cream.svg':svg_mark(CREAM,GOLD),
 'favicon-32.svg':tile(text='V',fs=58,sw=11,pad=18,radius=26),'favicon-32-vbe.svg':tile(fs=36,sw=10,pad=16,radius=26),'favicon-16.svg':fav16(),'whatsapp-dp.svg':circle_dp(),'app-icon.svg':tile()}
for n,s in files.items(): open(out+n,'w').write(s)
from weasyprint import HTML
def png(n,px):
    svg=open(out+n).read()
    HTML(string=f'<html><style>@page{{size:{px}px {px}px;margin:0}}body{{margin:0}}svg{{width:{px}px;height:{px}px;display:block}}</style><body>{svg}</body></html>').write_pdf('/tmp/t.pdf')
    o=out+n.replace('.svg',f'-{px}')
    subprocess.run(['pdftoppm','-r','96','-png','-singlefile','/tmp/t.pdf',o],check=True)
for n,px in [('favicon-32.svg',32),('favicon-32-vbe.svg',32),('favicon-16.svg',16),('whatsapp-dp.svg',640),('whatsapp-dp.svg',48),('app-icon.svg',180),('app-icon.svg',512)]: png(n,px)
print(os.listdir(out))
