import os,json,re
W=re.compile(r'[^\W_]+').findall
def N(s):return[w for w in W(s)if w!='I'and w[0].isupper()]
f=os.listdir('/input')[0]
d=json.load(open('/input/'+f))
n=d['name'];m=d['mood'];h=d['history'];s=d['message']
D={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
w=D[m]
q=set(W(s.lower()))
U=[l[6:]for l in h if l[:6]=='user: ']
r=list(dict.fromkeys([x for l in U if any(len(y)>2 and y in q for y in W(l.lower()))for x in N(l)]))
g=list(dict.fromkeys(N(s)))
e=[' '.join(g[i:i+3])for i in range(0,len(g),3)]
p=' '.join([n+',',w]+r)
C=[l[11:]for l in h if l[:11]=='companion: ']
if C and W(p.lower())==W(C[-1].lower()):p+=' again'
print(json.dumps({'reply':p,'remember':e}),file=open('/output/'+f[:-3]+'.out','w'))
