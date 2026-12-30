import numpy as np,collections,glob,os,json
from PIL import Image
exec(open('1_first_map.py').read().split("acc=[0]*6")[0])
acc=[0]*6
for n in ('Roadside','Bjork','Streets','Harajuku'):
    m=load(n)
    for i,(c,t) in enumerate(CAR):
        t=np.radians(t);a=m[:,:,c];a=a-lp(a,8).real
        z=lp(a*np.exp(-2j*np.pi*(x*np.cos(t)+y*np.sin(t))/Lp),5)[::4,::4];acc[i]=acc[i]+z/(abs(z)+4)
d=np.load(O+'shift.npy')[::2,::2]
G=[np.cos(np.radians(t))+np.sin(np.radians(t)) for _,t in CAR]
ok=np.ones(d.shape,bool);ok[160:570,90:350]=0  # leave out the deep part when fixing screen phases
off=[np.angle((acc[i]*np.exp(-2j*np.pi*d*G[i]/Lp))[ok].sum()) for i in range(6)]
cand=np.arange(-40,12.01,.25);sc=np.array([sum((acc[i]*np.exp(-1j*(off[i]+2*np.pi*s*G[i]/Lp))).real for i in range(6)).astype(np.float32) for s in cand])
H,W=d.shape;K=np.full((H,W),-1,int);seed=(300,470);K[seed]=sc[:,300,470].argmax();
import heapq
q=[(0,)+seed];done=np.zeros((H,W),bool);tot=sum(abs(a) for a in acc)
while q:
    _,i,j=heapq.heappop(q)
    if done[i,j]: continue
    done[i,j]=1
    for a,b in ((i+1,j),(i-1,j),(i,j+1),(i,j-1)):
        if 0<=a<H and 0<=b<W and not done[a,b]:
            k=K[i,j];lo=max(0,k-6);kk=lo+sc[lo:k+7,a,b].argmax();K[a,b]=kk
            heapq.heappush(q,(-sc[kk,a,b]/max(tot[a,b],.3),a,b))
d=cand[K];conf=np.take_along_axis(sc,K[None],0)[0]/tot
print('range',np.percentile(d,[0,1,5,25,50,75,95,99,100]),'agree %.3f'%conf[ok].mean(),'deep part %.3f'%conf[~ok].mean())
np.save(O+'shift2.npy',d)
lo,hi=d.min(),d.max();Image.fromarray(np.uint8((d-lo)/(hi-lo)*255)).resize((1000,1250)).save(O+'map2.png')
# absolute zero from the smeared strip: right edge rows are copies along x
for n in ('Roadside','Tennis','lain','Streets'):
    m=load(n);e=abs(np.diff(m,axis=1)).max(2);r=[]
    for yy in range(100,2400,100):
        s=e[yy-1:yy+2].max(0)[::-1];k=int(np.argmax(s>4));r.append((k,round(float(d[yy//4,-6]),1)))
    print(n,'smear width / relative shift',r[:12])
full=np.asarray(Image.fromarray(d.astype(np.float32)).resize((2000,2500),Image.BICUBIC));np.save(O+'full.npy',full)
