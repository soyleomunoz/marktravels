# Uso: python3 tools/cordillera_natural.py  -> /tmp/nat.json con los trazos (blanco, verde, dedos, esp, nieve) que van en svg.esc-cordillera de index.html. Necesita numpy.
# Cordillera natural con el carácter del logo: cresta irregular, cimas verdes con dedos que bajan por la ladera,
# vetas de nieve dentro del verde, espolones verdes en la parte blanca y base blanca.
import numpy as np, json, sys
rng=np.random.default_rng(7)
W=1600; BASE=420
X=np.arange(0,W+1,2.0)
# cumbres (x, y de la cima, pendiente)
P=[(40,330,.62),(215,232,.7),(420,150,.78),(585,262,.72),(730,312,.6),(905,268,.7),(1035,182,.74),(1175,82,.8),(1330,205,.72),(1460,178,.75),(1590,286,.66)]
def ruido(x, oct=5, base=96.0, seed=0):
    r=np.random.default_rng(seed); out=np.zeros_like(x); amp=1.0; tot=0
    per=base
    for o in range(oct):
        n=int(W/per)+3; v=r.uniform(-1,1,n)
        xi=x/per; i=np.floor(xi).astype(int); f=xi-i
        out+=amp*(v[i]*(1-f)+v[i+1]*f); tot+=amp; amp*=.5; per/=2
    return out/tot
ridge=np.min([y+s*np.abs(X-x) for x,y,s in P],axis=0)
rel=BASE-ridge
ridge=ridge+ruido(X,6,110,1)*(8+rel*.09)
ridge=np.minimum(ridge,BASE-14)
rel=BASE-ridge
def yr(x): return np.interp(x,X,ridge)
def pend(x): return np.interp(x+3,X,ridge)-np.interp(x-3,X,ridge)  # >0: baja hacia la derecha
# Borde inferior del verde: grueso en las cumbres, anguloso (escalones de distinto largo)
dep=rel*(.2+.2*(ruido(X,4,48,3)+1)/2)
saw=np.zeros_like(X); xx=0.0
while xx<W:
    per=rng.uniform(14,46); amp=rng.uniform(8,34); m=(X>=xx)&(X<xx+per)
    t=(X[m]-xx)/per; saw[m]=amp*np.where(t<.5,t*2,(1-t)*2)-amp*.5; xx+=per
edge=np.minimum(ridge+np.maximum(dep+saw*np.clip(rel/150,.3,1),3),BASE-6)
f=lambda pts:' L'.join(f'{a:.1f} {b:.1f}' for a,b in pts)
blanco='M0 '+str(BASE+40)+' L'+f(zip(X,ridge))+f' L{W} {BASE+40}Z'
verde='M'+f(zip(X,ridge))+' L'+f(zip(X[::-1],edge[::-1]))+'Z'
def lado(x):
    s=pend(x); return 1 if s>.15 else (-1 if s<-.15 else 0)
# Lenguas verdes anchas que bajan por la ladera
dedos=[]
for _ in range(44):
    x=rng.uniform(20,W-20); y0=np.interp(x,X,edge)-3; h=BASE-np.interp(x,X,ridge)
    if h<90: continue
    L=rng.uniform(.2,.5)*h; w=rng.uniform(8,20); ld=lado(x)
    tip=(x+ld*L*rng.uniform(.45,.75), min(y0+L,BASE-6))
    mid=(x+ld*L*.25+rng.uniform(-4,4)*ld, y0+L*.45)
    dedos.append(f'M{x-w:.1f} {y0:.1f} L{x+w:.1f} {y0:.1f} L{mid[0]+w*.35:.1f} {mid[1]:.1f} L{tip[0]:.1f} {tip[1]:.1f} L{mid[0]-w*.35:.1f} {mid[1]+4:.1f}Z')
# Rocas verdes sueltas en la parte blanca, bajo las cumbres altas
esp=[]
for x,y,sl in P:
    h=BASE-y
    if h<180: continue
    for k in range(3):
        cx=x+rng.uniform(-.45,.45)*h; e=np.interp(cx,X,edge); cy=e+rng.uniform(.25,.6)*(BASE-e)
        if cy>BASE-12: continue
        ld=lado(cx) or 1; L=rng.uniform(22,48); w=rng.uniform(5,11)
        esp.append(f'M{cx:.1f} {cy:.1f} L{cx+w:.1f} {cy+3:.1f} L{cx+ld*L*.7:.1f} {cy+L:.1f} L{cx-w*.6:.1f} {cy+L*.45:.1f}Z')
# Nieve: cuñas blancas que muerden el verde desde abajo y tajos dentro de él
nieve=[]
for _ in range(46):
    x=rng.uniform(20,W-20); r=np.interp(x,X,ridge); e=np.interp(x,X,edge); h=e-r
    if h<26: continue
    ld=lado(x); w=rng.uniform(4,9)
    if rng.random()<.55:  # muesca desde el borde inferior hacia la cresta
        tipx=x-ld*h*rng.uniform(.2,.4); tipy=r+h*rng.uniform(.32,.52)
        nieve.append(f'M{x-w:.1f} {e+2:.1f} L{x+w:.1f} {e+2:.1f} L{tipx:.1f} {tipy:.1f}Z')
    else:  # tajo interior inclinado
        y0=r+h*rng.uniform(.24,.38); L=h*rng.uniform(.3,.5); w=rng.uniform(2.2,4.5)
        nieve.append(f'M{x-w:.1f} {y0:.1f} L{x+w:.1f} {y0+1:.1f} L{x+ld*L*.8:.1f} {min(y0+L,e-3):.1f}Z')
json.dump({'blanco':blanco,'verde':verde,'dedos':' '.join(dedos),'esp':' '.join(esp),'nieve':' '.join(nieve),'top':float(ridge.min())},open('/tmp/nat.json','w'))
print('top',ridge.min(),len(dedos),len(esp),len(nieve))
