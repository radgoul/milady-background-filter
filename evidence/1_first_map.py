import numpy as np
from PIL import Image
D='traits/';O='out/';Lp=8*2**.5
def load(n): return np.asarray(Image.open(D+f'Background - {n}.png').convert('RGB')).astype(np.float32)
def blur1(a,s):
    r=int(3*s);k=np.exp(-np.arange(-r,r+1)**2/2/s/s);k/=k.sum();n=a.shape[1]+2*r
    return np.fft.ifft(np.fft.fft(a,n,axis=1)*np.fft.fft(k,n),axis=1)[:,r:r+a.shape[1]]
lp=lambda a,s:blur1(blur1(a,s).T,s).T
y,x=np.mgrid[:2500,:2000].astype(np.float32);S=2
CAR=[(0,108),(0,18),(1,162),(1,72),(2,90),(2,0)]
acc=[0]*6
for n in ('Roadside','Bjork','Streets','Harajuku'):
    m=load(n)
    for i,(c,t) in enumerate(CAR):
        t=np.radians(t);a=m[:,:,c];a=a-lp(a,8).real
        z=lp(a*np.exp(-2j*np.pi*(x*np.cos(t)+y*np.sin(t))/Lp),5)[::S,::S]
        acc[i]=acc[i]+z/(abs(z)+4)
    print(n,flush=True)
z=acc[5]+0;ph=np.angle(acc[5]);py=np.angle(acc[4])
# x-shift is only along the diagonal: solve shift s (dx=dy=s) using all six screens. dir gain g=cos t+sin t
best=None;cand=np.arange(-14,14.01,.25)
off=[None]*6
# constant phase of each screen from the flat margin of the map (median phase)
d=np.unwrap(np.unwrap(ph,axis=1),axis=0)*Lp/2/np.pi
d-=np.median(d)
for it in range(3):
    for i,(c,t) in enumerate(CAR):
        t=np.radians(t);g=np.cos(t)+np.sin(t)
        off[i]=np.angle((acc[i]*np.exp(-2j*np.pi*d*g/Lp)).sum())
    sc=[]
    for s in cand:
        q=0
        for i,(c,t) in enumerate(CAR):
            t=np.radians(t);g=np.cos(t)+np.sin(t)
            q=q+(acc[i]*np.exp(-1j*(off[i]+2*np.pi*s*g/Lp))).real
        sc.append(q.astype(np.float32))
    sc=np.array(sc);k=sc.argmax(0);d=cand[k];conf=sc.max(0)/sum(abs(a) for a in acc)
    print('round',it,'range',np.percentile(d,[0,1,5,25,50,75,95,99,100]),'agreement of six screens %.3f'%conf.mean(),flush=True)
np.save(O+'shift.npy',d.astype(np.float32))
lo,hi=d.min(),d.max();Image.fromarray(np.uint8((d-lo)/(hi-lo)*255)).save(O+'map.png')
