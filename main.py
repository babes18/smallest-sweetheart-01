import json as j,os,re
W=re.compile(r'\w+').findall
D='happy yay sad hug tired nap anxious safe angry vent excited hype lonely alone bored game'.split()
I,O=[os.getenv('MAKEFUN_'+x)for x in('INPUT_DIR','OUTPUT_DIR')]
for f in os.listdir(I):
 n,m,H,g=j.load(open(I+'/'+f)).values()
 R=[x for t in[h[6:]for h in H if h[0]=='u']if{x.lower()for x in W(g)if len(x)>2}&{y.lower()for y in W(t)if len(y)>2}for x in W(t)if x[0].isupper()]
 r=n+', '+D[D.index(m)+1]+' '+' '.join(R+['tell','me','more'])
 open(O+'/'+f[:-2]+'out','w').write(j.dumps({'reply':r,'remember':[x for x in W(g)if x[0].isupper()]}))
