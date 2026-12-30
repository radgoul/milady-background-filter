# do the unsolved backgrounds use the same map, stretched to a WIDE picture and then cropped?
import numpy as np,sys
from PIL import Image
D='traits/'
full=(np.asarray(Image.open('../hidden_map.png').resize((2000,2500),Image.BICUBIC)).astype(np.float32)-128)/127*12.8;f0=Image.fromarray(full)
H,W=2500,2000;yy,xx=np.mgrid[:H,:W].astype(np.float32);P=(512,1024);q=10
def box(a,k):
    c=np.cumsum(np.pad(a,((k,0),(0,0))),0);a=c[k:]-c[:-k];c=np.cumsum(np.pad(a,((0,0),(k,0))),1);return (c[:,k:]-c[:,:-k])/k/k
for job in sys.argv[1:]:
    nm,LL,base=job.split(':');LL=float(LL);zm=LL/float(base);m=np.asarray(Image.open(D+f'Background - {nm}.png').convert('RGB')).astype(np.float32);Z=[]
    for c,t in ((2,0),(2,90),(0,108),(0,198),(1,162),(1,72)):
        t=np.radians(t);a=m[:,:,c]-m[:,:,c].mean();z=(a*np.exp(-2j*np.pi*(xx*np.cos(t)+yy*np.sin(t))/LL)).astype(np.complex64)
        for _ in range(2): z=box(z,28)
        z=z[::q,::q];z=z/(abs(z)+1);Z.append((np.fft.fft2(z,P),np.cos(t)+np.sin(t),abs(z).sum()))
    den=sum(z[2] for z in Z);h,w=z.shape;res=[]
    for sy in sorted({1,1.028,round(zm,3),1.2}):
        for sx in np.r_[np.arange(1,2.05,.04),np.arange(2.1,3.3,.08)]*max(sy,zm):
            mw,mh=int(W*sx/q),int(H*sy/q)
            if mw+w>P[1]+40 or mh+h>P[0]+40: continue
            mp=np.asarray(f0.resize((mw,mh),Image.BOX))*zm
            num=0
            for z,g,_ in Z: num=num+abs(np.fft.ifft2(z*np.conj(np.fft.fft2(np.exp(2j*np.pi*mp*g/LL),P))))
            i=np.unravel_index(num.argmax(),P);dy=i[0]-(P[0] if i[0]>P[0]//2 else 0);dx=i[1]-(P[1] if i[1]>P[1]//2 else 0)
            res.append((round(float(num.max()/den),3),float(round(sy,3)),float(round(sx,2)),int(dx)*q,int(dy)*q))
    res.sort(reverse=True);print(nm.ljust(10),'LL',LL,res[:3],'middle score',sorted(r[0] for r in res)[len(res)//2],flush=True)
