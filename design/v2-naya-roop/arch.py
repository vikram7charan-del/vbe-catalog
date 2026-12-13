import math
def pointed(x0,x1,ys,apex_y,yb):
    """returns (path, centres) of pointed arch from base yb up to springing ys"""
    w=x1-x0; mx=(x0+x1)/2; h=ys-apex_y
    # centre of left arc on springing line: (cx-x0)^2 = (mx-cx)^2 + h^2
    cx=(mx*mx+h*h-x0*x0)/(2*(mx-x0)); r=cx-x0
    return cx,r
def arch_path(x0,x1,ys,apex_y,yb):
    cx,r=pointed(x0,x1,ys,apex_y,yb); mx=(x0+x1)/2; cx2=x0+x1-cx
    return f"M{x0:.2f} {yb:.2f}V{ys:.2f}A{r:.2f} {r:.2f} 0 0 1 {mx:.2f} {apex_y:.2f}A{r:.2f} {r:.2f} 0 0 1 {x1:.2f} {ys:.2f}V{yb:.2f}"
def cusped(x0,x1,ys,apex_y,yb,n=4):
    cx,r=pointed(x0,x1,ys,apex_y,yb); mx=(x0+x1)/2; cx2=x0+x1-cx
    # left arc angle from 180deg (point x0,ys) to apex angle
    a0=math.pi; a1=math.atan2(-(ys-apex_y),mx-cx)+2*math.pi if False else math.atan2(apex_y-ys,mx-cx)
    # angles measured in svg coords (y down): point = (cx+r cos t, ys + r sin t)
    t0=-math.pi; t1=math.atan2(apex_y-ys,mx-cx)
    pts=[]
    for i in range(n+1):
        t=t0+(t1-t0)*i/n; pts.append((cx+r*math.cos(t), ys+r*math.sin(t)))
    right=[(x0+x1-x,y) for x,y in reversed(pts[:-1])]
    allp=pts+right
    d=f"M{x0:.2f} {yb:.2f}V{ys:.2f}"
    for (xa,ya),(xb,yb2) in zip(allp,allp[1:]):
        ch=math.hypot(xb-xa,yb2-ya); rr=ch*0.62
        d+=f"A{rr:.2f} {rr:.2f} 0 0 1 {xb:.2f} {yb2:.2f}"
    d+=f"V{yb:.2f}"
    return d
