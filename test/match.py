"""Does the browser version do the same as the tested Python version? python -X utf8 test/match.py"""
import base64,io,subprocess,sys,os
from playwright.sync_api import sync_playwright as S
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
b=lambda p:'data:image/png;base64,'+base64.b64encode(open(p,'rb').read()).decode()
src=open(R+'/src/filter.js',encoding='utf8').read()
photo,out=sys.argv[1],sys.argv[2]
with S() as p:
    g=p.chromium.launch(channel='msedge').new_page();g.on('console',lambda m:print('page:',m.text));g.set_content('<canvas id=c></canvas>')
    r=g.evaluate('''async([code,map,photo])=>{const m=await import(URL.createObjectURL(new Blob([code],{type:'text/javascript'})));
    const im=async s=>{const i=new Image();i.src=s;await i.decode();return i};const f=m.makeFilter(document.getElementById('c'),await im(map));const ph=await im(photo);
    const q=Object.assign(document.createElement('canvas'),{width:ph.width,height:ph.height});q.getContext('2d').drawImage(ph,0,0);f.load(q);const t=performance.now();f.draw();f.gl.finish();
    return[document.getElementById('c').toDataURL('image/png'),performance.now()-t,f.gl.getError()]}''',[src,b(R+'/hidden_map.png'),b(photo)])
    open(out,'wb').write(base64.b64decode(r[0].split(',')[1]));print('ms',round(r[1]),'gl error',r[2])
