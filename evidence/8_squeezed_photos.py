# photo filtered at its own size, then squeezed to 2000x2500: find its size from the dots
RADS=eval(__import__("os").environ.get("RADS","(7,8,9,10)"))
import sys;exec(open('7_faint_dots.py').read().split("for nm in sys")[0])
if "FLIP" in __import__("os").environ: M=M[::-1].copy()
g=2;h,w_=H//g,W//g
def peak(F,fx,fy,tol):
    # best sharp point near (fx,fy)
    n,k=F.shape;iy=int(round(fy*H))%n;ix=int(round(fx*W));t=max(2,int(tol*W));ys=[(iy+a)%n for a in range(-t,t+1)];xs=[b for b in range(ix-t,ix+t+1) if 0<=b<k]
    s=F[np.ix_(ys,xs)];i=np.unravel_index(s.argmax(),s.shape);yy_=ys[i[0]];yy_=yy_-n if yy_>n//2 else yy_
    return float(s.max()/np.median(s)),xs[i[1]]/W,yy_/H
for job in sys.argv[1:]:
    nm,Lx,Ly=job.split(':');Lx,Ly=float(Lx),float(Ly);m=np.asarray(Image.open(D+f'Background - {nm}.png').convert('RGB')).astype(np.float32);out=[]
    for rad in RADS:
        L=rad*2**.5;ax,ay=Lx/L,Ly/L;u=np.zeros((H,W),np.float32)
        for _ in range(12): u=.5*u+.5*samp(M,yy-u*ay,xx-u*ax)
        sc=[];mx=my=0
        for c,t in ((2,0),(2,90),(0,18),(1,-18)):
            a=samp(m[:,:,c],yy-u*ay,xx-u*ax);F=abs(np.fft.rfft2((a-a.mean())*w));t=np.radians(t)
            s,px,py=peak(F,np.cos(t)/Lx,np.sin(t)/Ly,.004);sc.append(round(s))
            if (c,round(t,3))==(2,0): mx=1/px
            if c==2 and t>1: my=1/abs(py)
        out.append((round(float(np.mean(np.log(sc))),2),rad,sc,'photo about %d x %d = %.3f:1'%(W*L/mx,H*L/my,.8*my/mx)))
    out.sort(reverse=True);print(nm,*out[:3],'worst',out[-1][:3],sep='\n   ',flush=True)
