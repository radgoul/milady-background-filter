"""Tries the whole page like a visitor: python -X utf8 test/page.py <folder with test pictures>"""
import sys,os,io
from PIL import Image
from playwright.sync_api import sync_playwright as S
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));T=sys.argv[1]+'/'
with S() as p:
    b=p.chromium.launch(channel='msedge')
    for n,o in (('pc',dict(viewport=dict(width=1280,height=900))),('phone',dict(viewport=dict(width=390,height=844),is_mobile=True,has_touch=True,device_scale_factor=2)),('small',dict(viewport=dict(width=320,height=640),is_mobile=True))):
        g=b.new_context(**o).new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:m.type in('error','warning') and er.append(m.text));net=[];g.on('request',lambda r:r.url[:4]=='http' and net.append(r.url))
        g.goto('file:///'+R.replace('\\','/')+'/index.html');g.wait_for_selector('#save:not([disabled])');say=lambda:g.inner_text('#say');size=lambda:g.evaluate('[c.width,c.height]');g.wait_for_timeout(300)
        print(n,'start',say(),size(),'sideways',g.evaluate('document.documentElement.scrollWidth-innerWidth'));g.screenshot(path=T+f'p_{n}.png',full_page=True)
        if n=='small': continue
        if n=='phone':  # the share menu cannot be pressed by a test, so stand in for it
            g.evaluate("()=>{navigator.canShare=()=>true;navigator.share=async d=>{window.got=d.files[0].name+' '+d.files[0].size}}");g.click('#save');g.wait_for_function('window.got');print(' share menu got',g.evaluate('got'),'|',say())
            g.evaluate("()=>{navigator.share=async()=>{throw new DOMException('x','AbortError')}}");g.click('#save');g.wait_for_function("/Not saved/.test(document.getElementById('say').textContent)");print(' closed the menu:',say())
            g.evaluate("()=>{navigator.share=async()=>{throw new DOMException('x','NotAllowedError')}}")  # from here on it must fall back to a download
        def up(f): g.set_input_files('#file',T+f);g.wait_for_function("!/Opening/.test(document.getElementById('say').textContent)");return say(),size()
        def save():
            with g.expect_download() as d:g.click('#save')
            d.value.save_as(T+'out.png');return d.value.suggested_filename,Image.open(T+'out.png').size
        print(' wide',up('wide.png'),'crop slider',g.is_visible('#crop'));a=save();print(' saved',a)
        g.click('[data-v=own]');print(' own shape',size(),'crop slider',g.is_visible('#crop'),save());g.screenshot(path=T+f'q_{n}.png')
        print(' turned phone photo',up('wide rot.jpg'),'| tiny',up('tiny.png'),'| see-through',up('clear.png'),'| broken',up('bad.jpg'))
        px=lambda:hash(g.evaluate('c.toDataURL()'));up('wide.png');h=[];
        for s in '0123': g.click(f'[data-s="{s}"]');g.wait_for_timeout(120);h.append(px())
        print(' four steps differ',len(set(h))==4);v=[h[3]]
        for k,x in (('dot',14),('mix',80),('push',250)): g.evaluate("([k,x])=>{const i=document.getElementById(k);i.value=x;i.dispatchEvent(new Event('input'))}",[k,x]);g.wait_for_timeout(120);v.append(px())
        g.click('#reset');g.wait_for_timeout(150);print(' sliders change it',len(set(v))==4,'reset gives the same picture back',px()==h[3])
        g.evaluate("async()=>{const r=await new Promise(y=>c.toBlob(y));const d=new DataTransfer();d.items.add(new File([r],'pasted.png',{type:'image/png'}));dispatchEvent(new ClipboardEvent('paste',{clipboardData:d}))}");g.wait_for_timeout(700);print(' paste',say())
        g.evaluate("()=>{window.X=c.getContext('webgl2').getExtension('WEBGL_lose_context');X.loseContext()}");g.wait_for_timeout(200);l=say();g.evaluate('()=>X.restoreContext()');g.wait_for_timeout(900);print(' graphics lost and back:',l,'>',say(),g.is_enabled('#save'))
        print(' errors',er,'internet requests',net)
    b.close()
