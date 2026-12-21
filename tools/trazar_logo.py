# Uso: python3 tools/trazar_logo.py ruta/logo-blanco.png  (necesita numpy y contourpy)
# Traza las montañas, el sol y las aves del logo (logo-blanco.png) a trazos SVG.
import numpy as np, contourpy, json
from PIL import Image, ImageFilter
import sys
# Logo original sobre fondo blanco (906x907); no está en el repo, se pasa como argumento.
src=Image.open(sys.argv[1] if len(sys.argv)>1 else 'logo-blanco.png').convert('RGB')
K=6
def mascara(box, fn):
    c=src.crop(box); c=c.resize((c.width*K,c.height*K),Image.LANCZOS)
    a=np.asarray(c).astype(int); R,G,B=a[...,0],a[...,1],a[...,2]
    m=fn(R,G,B).astype(np.uint8)*255
    m=Image.fromarray(m).filter(ImageFilter.GaussianBlur(1.6))
    return np.asarray(m).astype(float)/255
def rdp(pts,eps):
    if len(pts)<3: return pts
    a,b=pts[0],pts[-1]; d=b-a; n=np.hypot(*d)
    if n==0: dist=np.hypot(*(pts-a).T)
    else: q=pts-a; dist=np.abs(d[0]*q[:,1]-d[1]*q[:,0])/n
    i=int(np.argmax(dist))
    if dist[i]>eps: return np.vstack([rdp(pts[:i+1],eps)[:-1],rdp(pts[i:],eps)])
    return np.vstack([a,b])
def contornos(m, eps=1.2):
    gen=contourpy.contour_generator(z=m, line_type='Separate')
    out=[]
    for ln in gen.lines(0.5):
        if len(ln)<8: continue
        ln=np.asarray(ln); h=len(ln)//2
        out.append(np.vstack([rdp(ln[:h+1],eps)[:-1],rdp(ln[h:],eps)]))
    return out
# Montañas (verde oscuro) y sol (rojo), sin las aves ni las letras
box=(188,262,752,358)
verde=lambda R,G,B:(G>R+18)&(G>B)&(R<140)
rojo=lambda R,G,B:(R>150)&(G<110)&(B<110)
mv=mascara(box,verde); mr=mascara(box,rojo)
ys,xs=np.where(mv>0.5)
x0,x1=xs.min(),xs.max(); y0,yb=ys.min(),ys.max()
# Color medio del verde del logo
c=src.crop(box); a=np.asarray(c.resize((c.width*K,c.height*K))).astype(int)
sel=verde(a[...,0],a[...,1],a[...,2]) & (np.asarray(Image.fromarray((mv*255).astype(np.uint8)))>200)
col=a[sel].mean(axis=0)
print('verde', '#%02x%02x%02x'%tuple(int(v) for v in col))
W=1600; S=W/(x1-x0); BASE=400
T=lambda p:(( p[:,0]-x0)*S, BASE-(yb-p[:,1])*S)
def camino(cs):
    out=[]
    for c in cs:
        X,Y=T(c); out.append('M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in zip(X,Y))+'Z')
    return ' '.join(out)
verde_d=camino(contornos(mv,1.0))
# Cuerpo blanco: bajo el borde superior del verde hasta la base (la "nieve" del logo)
cols=np.where((mv>0.5).any(axis=0))[0]
top=np.array([np.argmax(mv[:,x]>0.5) for x in range(mv.shape[1])])
has=(mv>0.5).any(axis=0)
pts=[]
for x in range(x0,x1+1):
    y=top[x] if has[x] else yb
    pts.append((x,y))
pts=np.array(pts,float); pts=rdp(pts,1.0)
poly=np.vstack([[x0,yb],pts,[x1,yb]])
X,Y=T(poly); blanco_d='M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in zip(X,Y))+'Z'
# Sol: ajustar círculo a los píxeles rojos (anillo)
ry,rx=np.where(mr>0.5)
Xr,Yr=T(np.c_[rx,ry].astype(float))
A=np.c_[2*Xr,2*Yr,np.ones_like(Xr)]; bb=Xr**2+Yr**2
cx,cy,cc=np.linalg.lstsq(A,bb,rcond=None)[0]; r=np.sqrt(cc+cx**2+cy**2)
# grosor: distancia radial media
d=np.hypot(Xr-cx,Yr-cy); grosor=np.percentile(d,95)-np.percentile(d,5)
print('top',BASE-(yb-y0)*S,'sol',cx,cy,r,grosor)
json.dump({'verde':verde_d,'blanco':blanco_d,'sol':[cx,cy,r,grosor],'top':BASE-(yb-y0)*S,'color':'#%02x%02x%02x'%tuple(int(v) for v in col)},open('montes.json','w'))
print(len(verde_d), len(blanco_d))
