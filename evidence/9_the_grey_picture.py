import numpy as np
from PIL import Image
f=(np.asarray(Image.open('../hidden_map.png').resize((2000,2500),Image.BICUBIC)).astype(np.float32)-128)/127*12.8;print('raw shift range px',f.min().round(2),f.max().round(2),'span',(f.max()-f.min()).round(2),'(Photoshop 10% full black to white = 25.5)')
print('percentiles',np.percentile(f,[.1,1,5,50,95,99,99.9]).round(2))
d=f[::4,::4];
def blob(y,x,R,name):
    y+=60;x+=60;s=np.pad(d,60,"reflect")[y-R:y+R+1,x-R:x+R+1];bg=np.percentile(s,92);w=np.clip(bg-s,0,None);w=np.where(w>.35*w.max(),w,0)
    # keep the piece connected to the middle
    m=np.zeros(w.shape,bool);m[R,R]=1
    for _ in range(4*R):
        n=m.copy();n[1:]|=m[:-1];n[:-1]|=m[1:];n[:,1:]|=m[:,:-1];n[:,:-1]|=m[:,1:];n&=w>0
        if (n==m).all(): break
        m=n
    w=w*m;yy,xx=np.mgrid[-R:R+1,-R:R+1];t=w.sum();cy,cx=(w*yy).sum()/t,(w*xx).sum()/t
    a,b,c=(w*(xx-cx)**2).sum()/t,(w*(yy-cy)**2).sum()/t,(w*(xx-cx)*(yy-cy)).sum()/t
    e=np.linalg.eigvalsh([[a,c],[c,b]]);print(name.ljust(26),'width %.0f height %.0f'%(4*2.3*a**.5,4*2.3*b**.5),'h/w %.2f'%((b/a)**.5),'long/short %.2f'%((e[1]/e[0])**.5),'depth %.1f'%(bg-s[R,R]))
k=2000/1725/4
for n,x,y,R in [('dot top middle',1045,220,20),('oval right middle',1180,920,40),('oval far right',1640,1620,28),('oval lower left',245,1890,32),('oval lower right',1410,1790,40),('oval right 2',1350,1420,34),('dab in left column',715,575,18),('dab under scratch',960,745,18),('small dot left of scratch',340,365,6),('small dot 2',485,430,6),('scratch end left',1005,525,7),('scratch end right',1545,593,7)]:
    blob(int(y*k),int(x*k),R,n)
# softness: how steep are the edges of soft marks and of the scratch?
g=np.hypot(*np.gradient(f[::2,::2]))/2;print('steepest slope px per px: soft area %.2f scratch %.2f'%(np.percentile(g[700:1000,:],99.9),g[290:350,570:900].max()))
# dab spacing along the scratch
x0,y0,x1,y1=1005,525,1545,593;s=2000/1725;t=np.linspace(0,1,1200);L=np.hypot(x1-x0,y1-y0)*s
p=np.mean([f[np.clip((y0+(y1-y0)*t)*s+o,0,2499).astype(int),((x0+(x1-x0)*t)*s).astype(int)] for o in range(-6,7,2)],0);p=p-np.convolve(p,np.ones(301)/301,'same')
S=abs(np.fft.rfft(p*np.hanning(1200)));o=np.argsort(S[3:60])[::-1][:5]+3;print('scratch length %.0f px, strongest spacings'%L,[(round(L/i,1),round(float(S[i]),0)) for i in o])
