import json,os,sys,urllib.request as u
U=os.environ['MAKEFUN_ENV_URL']
F='abcdefgh'
A=(6,1,3,6,10,15,22,0)
NB=[]
for i in range(32):
 r=i//4;f=i%4*2+r%2;t=[]
 for d in(-1,1):
  for e in(-1,1):
   a=r+d;b=f+e;c=r+2*d;q=f+2*e
   if 0<=a<8 and 0<=b<8:t.append((a*4+(b-a%2)//2,c*4+(q-c%2)//2 if 0<=c<8 and 0<=q<8 else -1,d))
 NB.append(t)
def jp(b,i,s,p,o):
 k=abs(b[i])>1;f=0
 for a,l,d in NB[i]:
  if l>=0 and(k or d==s)and b[a]*s<0 and b[l]==0:
   x=b[i];c=b[a];b[i]=0;b[a]=0;b[l]=x;q=p+[l]
   if x*x==1 and l//4 in(0,7):o.append(tuple(q))
   else:jp(b,l,s,q,o)
   b[l]=0;b[a]=c;b[i]=x;f=1
 if not f and len(p)>1:o.append(tuple(p))
def gn(b,s):
 o=[]
 for i,x in enumerate(b):
  if x*s>0:jp(b,i,s,[i],o)
 if o:return o
 q=[]
 for i,x in enumerate(b):
  if x*s>0:
   k=abs(x)>1
   for a,l,d in NB[i]:
    if(k or d==s)and b[a]==0:q.append((i,a))
 return q
def ev(b,s):
 v=0;m=0;t=0
 for i,x in enumerate(b):
  if x:
   t+=1;g=abs(x)>1
   w=150 if g else 100+A[i//4 if x>0 else 7-i//4]
   if x>0:v+=w;m+=150 if g else 100
   else:v-=w;m-=150 if g else 100
 return(v+m*(24-t)//48)*s
def ap(b,p):
 x=b[p[0]];b[p[0]]=0;c=[]
 for a,z in zip(p,p[1:]):
  if abs(a-z)in(7,9):
   m=(a+z)//2+(a//4&1);c.append((m,b[m]));b[m]=0
 y=p[-1]//4;b[p[-1]]=x*2 if x*x==1 and y in(0,7)else x
 return x,c
def un(b,p,x,c):
 b[p[-1]]=0
 for m,v in c:b[m]=v
 b[p[0]]=x
N=0;L=0;TT={};TL=6000000
class Z(Exception):pass
def sr(b,s,d,al,be,pl):
 global N
 N+=1
 if N>L:raise Z
 k=(tuple(b),s);e=TT.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1:al=max(al,e[1])
  else:be=min(be,e[1])
  if al>=be:return e[1]
 mv=gn(b,s)
 if not mv:return-9999+pl
 c=abs(mv[0][0]-mv[0][1])in(7,9)
 if d<=0 and not c:return ev(b,s)
 if e and e[3]in mv:mv.remove(e[3]);mv.insert(0,e[3])
 elif c:mv.sort(key=lambda m:-abs(b[(m[0]+m[1])//2+(m[0]//4&1)]))
 ao=al;bo=be;bv=-99999;bm=mv[0]
 for m in mv:
  x,cs=ap(b,m);sc=-sr(b,-s,d-1,-be,-al,pl+1);un(b,m,x,cs)
  if sc>bv:bv=sc;bm=m
  if sc>al:al=sc
  if al>=be:break
 f=2 if bv<=ao else 1 if bv>=bo else 0
 TT[k]=(d,bv,f,bm)
 if len(TT)>200000:TT.clear()
 return bv
def th(b,s,mv):
 global N,L,TL
 if len(mv)==1:return mv[0]
 if TL<=0:
  bv=-99999;bm=mv[0]
  for m in mv:
   x,cs=ap(b,m);v=-ev(b,-s);un(b,m,x,cs)
   if v>bv:bv=v;bm=m
  return bm
 N=0;L=min(8000,TL);bm=mv[0]
 for d in range(1,10):
  try:
   al=-99999;bb=bm
   mv.remove(bm);mv.insert(0,bm)
   for m in mv:
    x,cs=ap(b,m);sc=-sr(b,-s,d-1,-99999,-al,1);un(b,m,x,cs)
    if sc>al:al=sc;bb=m
  except Z:break
  bm=bb
 TL-=N
 return bm
M={'.':0,'b':1,'B':2,'w':-1,'W':-2}
def post(p,y):
 r=u.Request(U+p,data=json.dumps(y).encode(),headers={'content-type':'application/json'})
 with u.urlopen(r)as z:return json.load(z)
def sq(n):
 r=int(n[1])-1;return r*4+((ord(n[0])-97)-r%2)//2
def nm(i):
 r=i//4;return F[i%4*2+r%2]+str(r+1)
while True:
 g=post('/game',{})
 if g.get('status')=='done':break
 while g.get('status')=='your_move':
  t=g['position'].split();b=[M[c]for c in t[0]];s=1 if t[1]=='b'else-1
  mv=[tuple(sq(m[i:i+2])for i in range(0,len(m),2))for m in g['legal_moves']]
  c=th(b,s,mv)
  try:
   g=post('/move',{'game':g['game'],'move':''.join(nm(i)for i in c)})
  except Exception:
   g=post('/game',{})
   if g.get('status')=='your_move':g=post('/move',{'game':g['game'],'move':g['legal_moves'][0]})
 print('game',g['game'],g.get('outcome'),g.get('reason'),file=sys.stderr)
print('done',g.get('wins'),g.get('draws'),g.get('losses'),file=sys.stderr)
