# Uso: python3 tools/cordillera.py  (reescribe la cordillera del hero en index.html; luego correr generar_idiomas.py)
# Forma anterior de la cordillera (commit 3ca2f02) con los colores del logo: cimas verdes con vetas de nieve y la parte baja blanca.
import json, math, re
base=370
pk=[(0,base),(60,372),(180,288),(252,322),(410,184),(540,300),(625,262),(705,318),(800,334),(885,316),(1000,232),(1080,270),(1170,118),(1300,262),(1360,238),(1470,320),(1540,300),(1600,base)]
def ridge(x):
    for (x1,y1),(x2,y2) in zip(pk,pk[1:]):
        if x1<=x<=x2: return y1+(y2-y1)*(x-x1)/(x2-x1)
    return base
xs=[i*4 for i in range(401)]
top=[ridge(x) for x in xs]
# Borde inferior del verde: baja más bajo las cumbres altas y es dentado, como el corte del logo
def diente(x): 
    t=(x%46)/46; return (t*2-1 if t<.5 else 1-(t-.5)*2)  # triángulo -1..1
bot=[]
for x,r in zip(xs,top):
    h=max(base-r,0)
    bot.append(min(r+h*.52+h*.16*diente(x)+3*math.sin(x/9), base+2))
verde='M'+' L'.join(f'{x} {y:.1f}' for x,y in zip(xs,top))+' L'+' L'.join(f'{x} {y:.1f}' for x,y in reversed(list(zip(xs,bot))))+'Z'
blanco='M0 '+str(base)+' '+' '.join(f'L{x} {y}' for x,y in pk)+f' L1600 {base+60} L0 {base+60}Z'
# Vetas de nieve sobre el verde, bajando desde cada cumbre (como en la versión anterior)
def veta(x,y,d,h):
    pts=[(x,y)];cx,cy=x,y
    for k in range(4):
        cx+=d*h*(.17 if k%2==0 else .07); cy+=h*(.2 if k%2==0 else .12); pts.append((cx,cy))
    return 'M'+' L'.join(f'{a:.0f} {b:.0f}' for a,b in pts)
cimas=[(180,288,60),(410,184,140),(625,262,70),(1000,232,110),(1170,118,200),(1360,238,100),(1540,300,50)]
vet=' '.join(veta(x,y+4,-1,h*.8)+' '+veta(x+4,y+8,1,h*.5) for x,y,h in cimas)
p='index.html'; s=open(p).read()
a=s.index('<svg class="esc-cordillera"'); b=s.index('</svg>',a)+6; svg=s[a:b]
g=re.search(r'(<g class="capa" data-prof="12" mask="url\(#m-pie\)">\s*<g clip-path="url\(#c-sol\)">)<circle class="sol"[^>]*/>(</g>).*?(\n      </g>)',svg,re.S)
nuevo=(g.group(1)+'<circle class="sol" cx="800" cy="318" r="100" fill="var(--sun-fill)" stroke="var(--sun)" stroke-width="12"/>'+g.group(2)+
 f'\n        <path d="{blanco}" fill="var(--snow)"/>\n        <path d="{verde}" fill="var(--mt)"/>\n        <path d="{vet}" fill="none" stroke="var(--snow)" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'+g.group(3))
svg=svg.replace(g.group(0),nuevo)
svg=svg.replace('<!-- Sol, cordillera y nieve trazados desde el logo (tools/trazar_logo.py): iguales en modo oscuro y claro -->','<!-- Cordillera (forma propia) con los colores del logo: cimas verdes con nieve, parte baja blanca; sol con borde rojo e interior blanco. Igual en ambos modos -->')
s=s[:a]+svg+s[b:]; open(p,'w').write(s); print('ok')
