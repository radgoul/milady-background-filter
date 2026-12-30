# where does the hidden map sit in every background? search size, slide, flip
import numpy as np,sys,glob,os,json
from PIL import Image
D='traits/'
full=(np.asarray(Image.open('../hidden_map.png').resize((2000,2500),Image.BICUBIC)).astype(np.float32)-128)/127*12.8
H,W=2500,2000;yy,xx=np.mgrid[:H,:W].astype(np.float32)
def box(a,k):
    c=np.cumsum(np.pad(a,((k,0),(0,0))),0);a=c[k:]-c[:-k];c=np.cumsum(np.pad(a,((0,0),(k,0))),1);return (c[:,k:]-c[:,:-k])/k/k
def pitch(m):
    # strongest dot spacing in the blue channel along x and y
    b=m[:,:,2]-m[:,:,2].mean();best=[]
    for ax in (0,1):
        s=(abs(np.fft.rfft(b,axis=1-ax))**2).mean(ax);n=b.shape[1-ax];f=np.arange(len(s))/n
        ok=(f>1/17)&(f<1/8);bg=np.convolve(s,np.ones(61)/61,'same');r=np.where(ok,s/bg,0);best.append((n/int(r.argmax()),float(r.max())))
    return best
files=sorted(glob.glob(D+'Background - *.png'));part,n=int(sys.argv[1]),int(sys.argv[2])
f0=Image.fromarray(full);SC=(.8,.85,.9,.94,.97,1,1.014,1.028,1.05,1.08,1.12,1.2,1.35);out={}
for p in files[part::n]:
    nm=os.path.basename(p)[13:-4];im=Image.open(p).convert('RGB');sz=im.size;m=np.asarray(im).astype(np.float32)
    if m.shape[:2]!=(H,W): print(nm,'size',sz,flush=True);continue
    pt=pitch(m);L=pt[0][0] if pt[0][1]>pt[1][1] else pt[1][0]
    cand=[14.142,11.314];base=min(cand,key=lambda c:abs(np.log(L/c)));z0=L/base
    Ls=sorted({round(L,3),round(base,3)},key=lambda q:abs(q-L));res=[]
    for LL in Ls:
        Z=[]
        for c,t in ((2,0),(2,90),(0,108),(0,198),(1,162),(1,72)):
            t=np.radians(t);a=m[:,:,c]-m[:,:,c].mean();z=a*np.exp(-2j*np.pi*(xx*np.cos(t)+yy*np.sin(t))/LL)
            for _ in range(2): z=box(z.astype(np.complex64),28)
            z=z[::10,::10];z=z/(abs(z)+1);Z.append((np.fft.fft2(z,(640,512)),np.cos(t)+np.sin(t)))
        zm=LL/base;A=[np.fft.fft2(np.abs(np.fft.ifft2(z)),(640,512)) for z,_ in Z];nf=len(Z)
        for s in SC:
            mp=np.asarray(f0.resize((int(W*s/10),int(H*s/10)),Image.BOX))*zm
            M=np.conj(np.fft.fft2(np.ones(mp.shape),(640,512)));den=sum(np.fft.ifft2(a*M).real for a in A);ok=den>.55*den.max()
            for fl in (0,1,2):
                q=mp[:,::-1] if fl==1 else mp[::-1] if fl==2 else mp;num=0
                for z,g in Z: num=num+abs(np.fft.ifft2(z*np.conj(np.fft.fft2(np.exp(2j*np.pi*q*g/LL),(640,512)))))
                tot=np.where(ok,num/np.maximum(den,1e-6),0);i=np.unravel_index(tot.argmax(),tot.shape);dy=i[0]-(640 if i[0]>320 else 0);dx=i[1]-(512 if i[1]>256 else 0)
                res.append((round(float(tot.max()),3),s,'nxy'[fl],int(dx)*10,int(dy)*10,round(LL,2)))
    res.sort(reverse=True);out[nm]=res[:3];print(nm.ljust(11),'pitch %.2f (%.0f)'%(L,max(pt[0][1],pt[1][1])),res[0],res[1][:5],[r for r in res if r[2]!=res[0][2]][0][:3],flush=True)
json.dump(out,open(f'align{part}.json','w'))
