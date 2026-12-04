import json,os,urllib.request as U
def P(p,d):
 q=U.Request(os.environ['MAKEFUN_ENV_URL']+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'})
 return json.loads(U.urlopen(q).read())
NM=[];RC=[];NB=[];JB=[];MR=[]
for r in range(8):
 for k in range(4):
  f=2*k+(r&1)
  NM.append('abcdefgh'[f]+str(r+1));RC.append((r,f))
  nb=[];jb=[]
  for dr,df in((1,1),(1,-1),(-1,1),(-1,-1)):
   r1,f1=r+dr,f+df;r2,f2=r+2*dr,f+2*df
   nb.append(r1*4+f1//2 if 0<=r1<8 and 0<=f1<8 else -1)
   jb.append((r1*4+f1//2,r2*4+f2//2) if 0<=r2<8 and 0<=f2<8 else None)
  NB.append(nb);JB.append(jb);MR.append((7-r)*4+3-k)
PM=[4,6,6,4,6,8,8,6,8,11,11,8,11,14,14,11,14,17,17,14,18,22,22,18,24,28,28,24,0,0,0,0]
PK=[0,2,2,0,2,5,5,2,2,6,6,2,2,6,6,2,2,6,6,2,2,5,5,2,2,5,5,2,0,2,2,0]
OW={'b':'bB','w':'wW'};EN={'b':'wW','w':'bB'}
def jp(bd,i,sd):
 p=bd[i];out=[]
 for d in (range(4) if p.isupper() else ((0,1) if sd=='b' else (2,3))):
  t=JB[i][d]
  if t:
   m,l=t;e=bd[m]
   if e in EN[sd] and bd[l]=='.':
    nb=bd[:];nb[i]='.';nb[m]='.';v=150 if e.isupper() else 100
    if not p.isupper() and l//4==(7 if sd=='b' else 0):
     nb[l]=p.upper();out.append((nb,v+40,(i,l)))
    else:
     nb[l]=p;s=jp(nb,l,sd)
     if s:out+=[(b2,v+v2,(i,)+p2) for b2,v2,p2 in s]
     else:out.append((nb,v,(i,l)))
 return out
def gen(bd,sd):
 out=[]
 for i in range(32):
  if bd[i] in OW[sd]:out+=jp(bd,i,sd)
 if out:return out
 for i in range(32):
  p=bd[i]
  if p in OW[sd]:
   for d in (range(4) if p.isupper() else ((0,1) if sd=='b' else (2,3))):
    j=NB[i][d]
    if j>=0 and bd[j]=='.':
     nb=bd[:];nb[i]='.'
     nb[j]=p.upper() if not p.isupper() and j//4==(7 if sd=='b' else 0) else p
     out.append((nb,0,(i,j)))
 return out
def ap(bd,path):
 nb=bd[:];p=nb[path[0]];nb[path[0]]='.'
 for a,b in zip(path,path[1:]):
  ra,fa=RC[a];rb,fb=RC[b]
  if abs(rb-ra)==2:nb[((ra+rb)//2)*4+((fa+fb)//2)//2]='.'
 nb[path[-1]]=p.upper() if not p.isupper() and path[-1]//4 in (0,7) else p
 return nb
def ev(bd):
 s=0;t=0;mb=0;mw=0
 for i,p in enumerate(bd):
  if p=='b':s+=100+PM[i];mb+=100;t+=1
  elif p=='B':s+=150+PK[i];mb+=150;t+=1
  elif p=='w':s-=100+PM[MR[i]];mw+=100;t+=1
  elif p=='W':s-=150+PK[MR[i]];mw+=150;t+=1
 s+=(mb-mw)*(24-t)//48
 return s
TT={};ND=0;CAP=0;LEFT=9500000
class TO(Exception):pass
def qs(bd,sd,a,b):
 global ND;ND+=1
 if ND>CAP:raise TO
 ms=gen(bd,sd)
 if not ms:return -99999
 if ms[0][1]==0:return (1 if sd=='b' else -1)*ev(bd)
 s=-10**9;od='w' if sd=='b' else 'b'
 for nb,v,pt in sorted(ms,key=lambda m:-m[1]):
  s=max(s,-qs(nb,od,-b,-a));a=max(a,s)
  if a>=b:break
 return s
def sr(bd,sd,d,a,b,ply):
 global ND;ND+=1
 if ND>CAP:raise TO
 if d<=0:return qs(bd,sd,a,b)
 k=''.join(bd)+sd;e=TT.get(k);a0=a
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1:a=max(a,e[1])
  else:b=min(b,e[1])
  if a>=b:return e[1]
 ms=gen(bd,sd)
 if not ms:return -99999+ply
 od='w' if sd=='b' else 'b'
 ms.sort(key=lambda m:(e and m[2]!=e[3],-m[1]))
 s=-10**9;bm=None;i=0
 for nb,v,pt in ms:
  if i==0:sc=-sr(nb,od,d-1,-b,-a,ply+1)
  else:
   sc=-sr(nb,od,d-1,-a-1,-a,ply+1)
   if sc>a and sc<b:sc=-sr(nb,od,d-1,-b,-a,ply+1)
  i+=1
  if sc>s:s=sc;bm=pt
  a=max(a,s)
  if a>=b:break
 if bm:TT[k]=(d,s,2 if s<=a0 else 1 if s>=b else 0,bm)
 return s
def choose(g):
 global ND,CAP,LEFT
 pos=g['position'].split();bd=list(pos[0]);sd=pos[1]
 lm=g['legal_moves']
 if len(lm)==1:return lm[0]
 est=(g['games']-g['game'])*30+max(0,400-g['plies'])//2+30
 CAP=ND+min(80000,max(4000,LEFT//max(10,est)));n0=ND;TT.clear()
 roots=[(ap(bd,tuple(NM.index(s[i:i+2]) for i in range(0,len(s),2))),s) for s in lm]
 bm=lm[0];od='w' if sd=='b' else 'b'
 try:
  d=1
  while ND<CAP:
   s0=ND;bs=-10**9;a=-10**9;tm=bm
   for nb,s in roots:
    sc=-sr(nb,od,d,-10**9,-a,1)
    if sc>bs:bs=sc;tm=s
    a=max(a,bs)
   bm=tm
   d+=1
   if ND-s0>=CAP-ND:break
 except TO:pass
 LEFT-=ND-n0
 return bm
while 1:
 g=P('/game',{})
 if g.get('status')=='done':break
 while g.get('status')=='your_move':
  try:m=choose(g)
  except Exception:m=g['legal_moves'][0]
  g=P('/move',{'game':g['game'],'move':m})
