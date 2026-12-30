import sys;src=open('5_wide_photos.py').read().split("for job in")[0];exec(src)
nm,LL,base,sx0,sy0=sys.argv[1].split(':');LL,base,sx0,sy0=map(float,(LL,base,sx0,sy0))
m=np.asarray(Image.open(D+f'Background - {nm}.png').convert('RGB')).astype(np.float32)
def prep(LL):
    Z=[]
    for c,t in ((2,0),(2,90),(0,108),(0,198),(1,162),(1,72)):
        t=np.radians(t);a=m[:,:,c]-m[:,:,c].mean();z=(a*np.exp(-2j*np.pi*(xx*np.cos(t)+yy*np.sin(t))/LL)).astype(np.complex64)
        for _ in range(2): z=box(z,28)
        z=z[::q,::q];z=z/(abs(z)+1);Z.append((np.fft.fft2(z,P),np.cos(t)+np.sin(t),abs(z).sum()))
    return Z
def score(Z,LL,sx,sy,zm):
    mw,mh=int(W*sx/q),int(H*sy/q);mp=np.asarray(f0.resize((mw,mh),Image.BOX))*zm;num=0
    for z,g,_ in Z: num=num+abs(np.fft.ifft2(z*np.conj(np.fft.fft2(np.exp(2j*np.pi*mp*g/LL),P))))
    i=np.unravel_index(num.argmax(),P);dy=i[0]-(P[0] if i[0]>P[0]//2 else 0);dx=i[1]-(P[1] if i[1]>P[1]//2 else 0)
    return float(num.max()/sum(z[2] for z in Z)),dx*q,dy*q
best=(0,);cur=[LL,sx0,sy0];Z=prep(LL)
for step in (.08,.04,.02,.01):
    for it in range(3):
        old=best
        for a in (-1,0,1):
            for b in (-1,0,1):
                s=score(Z,cur[0],cur[1]+a*step*1.5,cur[2]+b*step,cur[0]/base)
                if s[0]>best[0]: best=(s[0],cur[0],cur[1]+a*step*1.5,cur[2]+b*step,s[1],s[2])
        cur[1:]=best[2:4]
        if best==old: break
for L2 in np.arange(LL*.985,LL*1.0151,LL*.003):
    s=score(prep(L2),L2,cur[1],cur[2],L2/base)
    if s[0]>best[0]: best=(s[0],L2,cur[1],cur[2],s[1],s[2])
print(nm,'match %.3f dots %.3f stretch x %.3f y %.3f moved %d %d'%best,'| wide picture was %.0f x %.0f, shape %.3f:1'%(W*best[2],H*best[3],best[2]*.8/best[3]))
