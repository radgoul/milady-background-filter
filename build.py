"""Puts everything in one file: python -X utf8 build.py"""
import base64,re
R=lambda p:open(p,encoding='utf8').read()
b=lambda p,t:'data:image/%s;base64,'%t+base64.b64encode(open(p,'rb').read()).decode()
sig=R('src/signature.txt');assert '*/' not in sig
d=dict(filter=re.sub(r'^export ','',R('src/filter.js'),flags=re.M),sig='/*!\n'+sig+'\n*/',map=b('hidden_map.png','png'),example=b('example.jpg','jpeg'))
t=R('src/page.html')
for k,v in d.items(): assert t.count('{{%s}}'%k)==1;t=t.replace('{{%s}}'%k,v)
open('index.html','w',encoding='utf8',newline='\n').write(t);print(len(t)//1024,'KB')
