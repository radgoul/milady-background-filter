# take the push out with the map, then look for sharp dot peaks at any size
import numpy as np,sys
from PIL import Image
D='traits/';H,W=2500,2000;yy,xx=np.mgrid[:H,:W].astype(np.float32)
M=(np.asarray(Image.open('../hidden_map.png').resize((2000,2500),Image.BICUBIC)).astype(np.float32)-128)/127*12.8
def samp(a,y,x):
    y=np.clip(y,0,H-1.001);x=np.clip(x,0,W-1.001);i=y.astype(int);j=x.astype(int);fy=y-i;fx=x-j
    return a[i,j]*(1-fy)*(1-fx)+a[i+1,j]*fy*(1-fx)+a[i,j+1]*(1-fy)*fx+a[i+1,j+1]*fy*fx
u=np.zeros((H,W),np.float32)
for _ in range(20): u=.5*u+.5*samp(M,yy-u,xx-u)
w=np.outer(np.hanning(H),np.hanning(W)).astype(np.float32)
for nm in sys.argv[1:]:
    m=np.asarray(Image.open(D+f'Background - {nm}.png').convert('RGB')).astype(np.float32)
    for tag,c in (('red',0),('blue',2)):
        for lab,a in (('as is',m[:,:,c]),('push undone',samp(m[:,:,c],yy-u,xx-u))):
            S=abs(np.fft.rfft2((a-a.mean())*w));fy=np.fft.fftfreq(H)[:,None];fx=np.fft.rfftfreq(W)[None];r=np.hypot(fy,fx)
            S2=S*np.clip(r,.01,1)**1.5*((r>.045)&(r<.45));i=np.unravel_index(S2.argmax(),S2.shape)
            print(nm.ljust(9),tag.ljust(4),lab.ljust(11),'spacing %.3f angle %.1f sharp %.0f'%(1/r[i],np.degrees(np.arctan2(fy[i[0],0],fx[0,i[1]])),S2.max()/np.median(S2[S2>0])),flush=True)
