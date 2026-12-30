import numpy as np,glob,os
from PIL import Image
D='traits/';O='out/'
full=(np.asarray(Image.open('../hidden_map.png').resize((2000,2500),Image.BICUBIC)).astype(np.float32)-128)/127*12.8
H,W=2500,2000;yy,xx=np.mgrid[:H,:W].astype(np.float32)
def samp(a,y,x):
    y=np.clip(y,0,H-1.001);x=np.clip(x,0,W-1.001);i=y.astype(int);j=x.astype(int);fy=y-i;fx=x-j
    return a[i,j]*(1-fy)*(1-fx)+a[i+1,j]*fy*(1-fx)+a[i,j+1]*(1-fy)*fx+a[i+1,j+1]*fy*fx
def inv(s):
    u=np.zeros((H,W),np.float32)
    for _ in range(25): u=.5*u+.5*samp(full*s,yy-u,xx-u)
    return u
U=inv(1);UF=U[::-1,::-1]   # control: same warp turned upside down
hy=np.hanning(H)[:,None].astype(np.float32);hx=np.hanning(W).astype(np.float32)
def spec(b,pmax=17,pmin=8):
    b=b-b.mean();F=abs(np.fft.rfft2(b*hy*hx,(5000,4000)));fy=np.fft.fftfreq(5000);fx=np.fft.rfftfreq(4000);r=np.hypot(fy[:,None],fx)
    F[(r<1/pmax)|(r>1/pmin)]=0;med=np.median(F[F>0]);i=np.unravel_index(F.argmax(),F.shape);return F[i]/med,1/r[i],np.degrees(np.arctan2(fy[i[0]],fx[i[1]]))%180
if __name__=='__main__':
  for f in [D+f'Background - {n}.png' for n in __import__('sys').argv[1:]] or sorted(glob.glob(D+'Background*')):
    n=os.path.basename(f)[13:-4];m=np.asarray(Image.open(f).convert('RGB')).astype(np.float32);o=[]
    for c,k in enumerate('RGB'):
        a=m[:,:,c];s0=spec(a);s1=spec(samp(a,yy-U,xx-U));s2=spec(samp(a,yy-UF,xx-UF))
        o.append('%s raw %4.0f undone %5.0f (%.2fpx %5.1f) flipped %3.0f'%(k,s0[0],s1[0],s1[1],s1[2],s2[0]))
    print(n.ljust(10),' | '.join(o),flush=True)
