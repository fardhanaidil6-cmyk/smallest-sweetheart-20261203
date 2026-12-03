import json,os,re
F=re.findall
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'calm','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
f=os.listdir('/input')[0]
d=json.load(open('/input/'+f))
m={w.lower()for w in F(r'\w+',d['message'])if len(w)>2}
r=[]
for h in d['history']:
 if h[0]=='u':
  t=h[6:];w=F(r'\w+',t)
  if any(len(x)>2 and x.lower() in m for x in w):
   r+=[x for x in w if x[0].isupper() and x!='I']
s=', '.join([d['name']+', '+M[d['mood']]+'! hey']+r)+'.'
o={'reply':s,'remember':[x for x in F(r'\w+',d['message'])if x[0].isupper() and x!='I']}
open('/output/'+f[:-3]+'.out','w').write(json.dumps(o)+'\n')
