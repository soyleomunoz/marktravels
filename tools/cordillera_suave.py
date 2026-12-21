# Uso: python3 tools/cordillera_suave.py  -> /tmp/suave.json con los trazos (blanco, sombra, roca) de svg.esc-cordillera en index.html. Necesita numpy.
# Cordillera con la silueta de la versión natural (52a7df7): roca verde en las crestas y nieve blanca continua.
# Sin polígonos ni triángulos: el borde roca/nieve baja en lóbulos curvos por las laderas y la nieve tiene una
# sombra suave en la cara derecha de cada cumbre para dar volumen.
import numpy as np, json
W=1600; BASE=420
X=np.arange(0,W+1,2.0)
P=[(40,330,.62),(215,232,.7),(420,150,.78),(585,262,.72),(730,312,.6),(905,268,.7),(1035,182,.74),(1175,82,.8),(1330,205,.72),(1460,178,.75),(1590,286,.66)]
def ruido(x, oct=5, base=96.0, seed=0, suave=False):
    r=np.random.default_rng(seed); out=np.zeros_like(x); amp=1.0; tot=0; per=base
    for o in range(oct):
        n=int(W/per)+3; v=r.uniform(-1,1,n)
        xi=x/per; i=np.floor(xi).astype(int); f=xi-i
        if suave: f=(1-np.cos(f*np.pi))/2
        out+=amp*(v[i]*(1-f)+v[i+1]*f); tot+=amp; amp*=.5; per/=2
    return out/tot
ridge=np.min([y+s*np.abs(X-x) for x,y,s in P],axis=0)
rel=BASE-ridge
ridge=ridge+ruido(X,5,110,1)*(6+rel*.07)
ridge=np.minimum(ridge,BASE-14); rel=BASE-ridge
rng=np.random.default_rng(11)
def curva(pts, mover=True):
    p=np.asarray(pts,float); s=f'M{p[0,0]:.1f} {p[0,1]:.1f}' if mover else ''
    for i in range(len(p)-1):
        p0=p[max(i-1,0)]; p1=p[i]; p2=p[i+1]; p3=p[min(i+2,len(p)-1)]
        c1=p1+(p2-p0)/6; c2=p2-(p3-p1)/6
        s+=f' C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}'
    return s
poly=lambda pts:' L'.join(f'{a:.1f} {b:.1f}' for a,b in pts)
# Borde roca/nieve: profundidad base suave + lóbulos gaussianos que bajan por las laderas
dep=rel*(.14+.08*(ruido(X,3,170,3,True)+1)/2)+4
for x,y,s in P:
    h=BASE-y
    n=int(2+h/60)
    for k in range(n):
        cx=x+rng.uniform(-.85,.85)*h*.85; w=rng.uniform(16,30)+h*.04; a=rng.uniform(.06,.16)*h
        dep+=a*np.exp(-((X-cx)/w)**2)
dep=np.minimum(dep,rel*.45)
borde=np.minimum(ridge+dep,BASE-10)
# suavizar el borde (media móvil) para que la línea sea fluida
k=np.ones(9)/9; borde=np.convolve(np.pad(borde,4,mode='edge'),k,mode='valid')
borde=np.maximum(borde,ridge+3)
ib=np.arange(0,len(X),6); bp=list(zip(X[ib],borde[ib]))
if bp[-1][0]!=W: bp.append((W,borde[-1]))
blanco='M0 '+f'{BASE+40}'+' L'+poly(zip(X,ridge))+f' L{W} {BASE+40}Z'
roca='M'+poly(zip(X,ridge))+f' L{bp[-1][0]:.1f} {bp[-1][1]:.1f}'+curva(bp[::-1],False)+'Z'
# Sombra suave de la nieve: cara derecha de cada cumbre alta, separada por un lomo curvo
somb=[]
cimas=sorted(P)
for i,(x,y,s) in enumerate(cimas):
    h=BASE-y
    if h<120: continue
    xn=cimas[i+1][0] if i+1<len(cimas) else W
    m=(X>x)&(X<xn); xv=X[m][np.argmax(ridge[m])] if m.any() else W   # valle a la derecha
    yp=float(np.interp(x,X,ridge))
    t=np.linspace(0,1,9)
    lomo=[(x+h*(.08*tt+.16*tt*tt)+4*np.sin(tt*5+x), yp+(BASE+6-yp)*tt) for tt in t]
    lad=[(xx,float(np.interp(xx,X,ridge))) for xx in np.arange(x,xv+1,4)]
    yv=float(np.interp(xv,X,ridge))
    valle=[(xv-(h*.05)*tt*tt, yv+(BASE+6-yv)*tt) for tt in t]          # lomo del valle, de arriba hacia abajo
    somb.append(curva(lomo)+' L'+f'{valle[-1][0]:.1f} {valle[-1][1]:.1f}'+curva(valle[::-1],False)+' L'+poly(lad[::-1])+'Z')
json.dump({'blanco':blanco,'roca':roca,'sombra':' '.join(somb)},open('/tmp/suave.json','w'))
print('ok',ridge.min())
