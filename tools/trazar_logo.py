# Uso: python3 tools/trazar_logo.py ruta/logo-blanco.png  -> montes.json (necesita numpy y contourpy)
# Traza desde el logo la cordillera (verde), su relleno blanco, el sol (anillo rojo) y los 2 cóndores,
# todo en el mismo sistema de coordenadas, para que el hero sea igual al dibujo del logo.
import sys, json, numpy as np, contourpy
from PIL import Image, ImageFilter
src=Image.open(sys.argv[1] if len(sys.argv)>1 else 'logo-blanco.png').convert('RGB')
K=6
BOX=(186,262,836,358)   # cordillera, sol y aves del logo de 906x907
def mascara(fn):
    c=src.crop(BOX); c=c.resize((c.width*K,c.height*K),Image.LANCZOS)
    a=np.asarray(c).astype(int); m=fn(a[...,0],a[...,1],a[...,2]).astype(np.uint8)*255
    return np.asarray(Image.fromarray(m).filter(ImageFilter.GaussianBlur(1.6))).astype(float)/255
def rdp(p,e):
    if len(p)<3: return p
    a,b=p[0],p[-1]; d=b-a; n=np.hypot(*d); q=p-a
    dist=np.hypot(*q.T) if n==0 else np.abs(d[0]*q[:,1]-d[1]*q[:,0])/n
    i=int(np.argmax(dist))
    return np.vstack([rdp(p[:i+1],e)[:-1],rdp(p[i:],e)]) if dist[i]>e else np.vstack([a,b])
def contornos(m,e=1.0,minlen=8):
    out=[]
    for ln in contourpy.contour_generator(z=m,line_type='Separate').lines(.5):
        if len(ln)<minlen: continue
        ln=np.asarray(ln); h=len(ln)//2; out.append(np.vstack([rdp(ln[:h+1],e)[:-1],rdp(ln[h:],e)]))
    return out
verde=mascara(lambda R,G,B:(G>R+18)&(G>B)&(R<140))
rojo=mascara(lambda R,G,B:(R>150)&(G<110)&(B<110))
negro=mascara(lambda R,G,B:(R<95)&(G<95)&(B<95)&(abs(G-R)<22)&(abs(B-R)<22))
ys,xs=np.where(verde>.5); x0,x1,y0,yb=xs.min(),xs.max(),ys.min(),ys.max()
S=1600/(x1-x0); BASE=400
T=lambda p:((p[:,0]-x0)*S, BASE-(yb-p[:,1])*S)
def camino(cs):
    r=[]
    for c in cs:
        X,Y=T(c); r.append('M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in zip(X,Y))+'Z')
    return ' '.join(r)
# relleno blanco: bajo el borde superior del verde
has=(verde>.5).any(axis=0); top=np.argmax(verde>.5,axis=0)
pts=np.array([(x,top[x] if has[x] else yb) for x in range(x0,x1+1)],float); pts=rdp(pts,1.0)
X,Y=T(np.vstack([[x0,yb],pts,[x1,yb]])); blanco='M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in zip(X,Y))+'Z'
# sol
ry,rx=np.where(rojo>.5); Xr,Yr=T(np.c_[rx,ry].astype(float))
A=np.c_[2*Xr,2*Yr,np.ones_like(Xr)]; cx,cy,cc=np.linalg.lstsq(A,Xr**2+Yr**2,rcond=None)[0]; r=float(np.sqrt(cc+cx**2+cy**2))
d=np.hypot(Xr-cx,Yr-cy); g=float(np.percentile(d,95)-np.percentile(d,5))
# aves: solo lo negro a la derecha de la cordillera y por encima de su base (sin las letras)
negro[:, :int((x1-x0)*0.85+x0)]=0
negro[int((yb-y0)*.95+y0):, :]=0
aves=[c for c in contornos(negro,.8,6) if len(c)>4]
cimaY=float(BASE-(yb-y0)*S); avesY=[float(T(c)[1].min()) for c in aves]
json.dump({'verde':camino(contornos(verde)),'blanco':blanco,'sol':[float(cx),float(cy),r,g],'aves':[camino([c]) for c in aves],
           'cima':cimaY,'aves_top':min(avesY) if avesY else cimaY,'ancho':float(max([T(c)[0].max() for c in aves]+[1600]))},open('montes.json','w'))
print('cima',cimaY,'aves',len(aves),'top aves',min(avesY) if avesY else None,'sol',cx,cy,r,g)
