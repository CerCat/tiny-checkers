import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
S=[];J=[]
for i in range(32):
 r=i//4;f=(i%4)*2+(r&1)
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a,b=r+dr,f+df;S.append(a*4+b//2 if 0<=a<8 and 0<=b<8 else -1)
  c,d=r+2*dr,f+2*df;J.append(c*4+d//2 if 0<=c<8 and 0<=d<8 else -1)
N=[F[(i%4)*2+(i//4&1)]+str(i//4+1) for i in range(32)]
MP=[-1,8,4,8,0,0,0,-1,1,5,5,5,4,7,7,3,6,10,10,10,11,14,14,10,15,16,16,16,0,0,0,-1]
KP=[-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6]
z=1
def R():
 global z;z=(z*6364136223846793005+1442695040888963407)&((1<<64)-1);return z
Z=[[R() for _ in range(32)] for _ in range(5)];ZS=R();ZQ=[R() for _ in range(41)]
B=[0]*32;H=0;Q=0;U=[];TT={};NC=0;BD=16000
HI=[0]*1024
class AB(Exception):pass
def post(p,y):
 q=u.Request(E+p,data=json.dumps(y).encode())
 with u.urlopen(q) as r:return json.load(r)
def parse(t):
 global H,Q
 a,b,c=t.split();h=0
 for i,ch in enumerate(a):
  p="bBwW".find(ch)+1;B[i]=p
  if p:h^=Z[p][i]
 s=0 if b=='b' else 1
 if s:h^=ZS
 Q=int(c);h^=ZQ[Q];H=h
 return s
def jmps(b,sq,pc,pa,ca,ou):
 sd=(pc-1)//2;an=False
 ds=range(4) if pc%2==0 else range(2*sd,2*sd+2)
 for d in ds:
  l=J[sq*4+d]
  if l<0 or b[l]:continue
  m=S[sq*4+d];mp=b[m]
  if mp==0 or (mp-1)//2==sd:continue
  an=True;b[m]=0;pa.append(l);ca.append((m,mp))
  if pc%2==1 and((sd==0 and l>=28)or(sd==1 and l<4)):ou.append((tuple(pa),tuple(ca),True))
  else:jmps(b,l,pc,pa,ca,ou)
  pa.pop();ca.pop();b[m]=mp
 if not an and ca:ou.append((tuple(pa),tuple(ca),False))
def gen(b,s):
 cp=[]
 for sq in range(32):
  pc=b[sq]
  if pc==0 or (pc-1)//2!=s:continue
  b[sq]=0;jmps(b,sq,pc,[sq],[],cp);b[sq]=pc
 if cp:return cp
 ou=[]
 for sq in range(32):
  pc=b[sq]
  if pc==0 or (pc-1)//2!=s:continue
  ds=range(4) if pc%2==0 else range(2*s,2*s+2)
  for d in ds:
   t=S[sq*4+d]
   if t>=0 and b[t]==0:
    w=pc%2==1 and((s==0 and t>=28)or(s==1 and t<4))
    ou.append(((sq,t),(),w))
 return ou
def mk(m):
 global H,Q
 p,c,w=m;f,t=p[0],p[-1];pc=B[f]
 U.append((f,t,pc,c,H,Q));H^=ZQ[Q];H^=Z[pc][f];B[f]=0
 for s,v in c:H^=Z[v][s];B[s]=0
 n=pc+1 if w else pc;B[t]=n;H^=Z[n][t]
 Q=0 if c else Q+1;H^=ZQ[Q];H^=ZS
def un():
 global H,Q
 f,t,pc,c,h,q=U.pop();B[t]=0;B[f]=pc
 for s,v in c:B[s]=v
 H,Q=h,q
def ev(b):
 mt=0;ps=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1;k=p%2==0;v=175 if k else 100
   t=(KP if k else MP)[i if p<3 else 31-i]
   if p<3:mt+=v;ps+=t
   else:mt-=v;ps-=t
 return mt+ps+mt*(24-n)//24
def qs(a,bt,pl,s):
 global NC
 NC+=1
 if NC>BD:raise AB
 if Q>=40:return 0
 ms=gen(B,s)
 if not ms:return -100000+pl
 if ms[0][1]:
  be=-1000000
  for m in ms:
   mk(m);v=-qs(-bt,-a,pl+1,1-s);un()
   if v>be:be=v
   if v>a:a=v
   if a>=bt:break
  return be
 v=ev(B)
 return v if s==0 else -v
def srch(d,a,bt,pl,s):
 global NC
 NC+=1
 if NC>BD:raise AB
 if Q>=40:return 0
 e=TT.get(H);bm=None
 if e:
  sc,dd,fl,bm=e
  if dd>=d:
   if fl==0:return sc
   if fl==1 and sc>=bt:return sc
   if fl==2 and sc<=a:return sc
 if d<=0:return qs(a,bt,pl,s)
 ms=gen(B,s)
 if not ms:return -100000+pl
 ms.sort(key=lambda m:(-1000000 if m==bm else(-sum(100+75*(v%2==0) for _,v in m[1]) if m[1] else -HI[m[0][0]*32+m[0][-1]])))
 be=-1000000;bm2=None;al=a
 for m in ms:
  mk(m);v=-srch(d-1,-bt,-al,pl+1,1-s);un()
  if v>be:be=v;bm2=m
  if v>al:al=v
  if al>=bt:break
 TT[H]=(be,d,0 if be>a and be<bt else(1 if be>=bt else 2),bm2)
 if bm2 and not bm2[1]:HI[bm2[0][0]*32+bm2[0][-1]]+=d*d
 return be
def root(t):
 global NC
 s=parse(t);lg=gen(B,s)
 if len(lg)==1:return lg[0]
 be=lg[0]
 for d in range(1,13):
  NC=0
  try:
   al=-10**9;cu=be
   for m in lg:
    mk(m);v=-srch(d-1,-10**9,-al,1,1-s);un()
    if v>al:al=v;cu=m
   be=cu
  except AB:
   parse(t);break
 return be
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  mv=root(g["position"])
  t=''.join(N[x] for x in mv[0])
  if t not in g["legal_moves"]:t=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":t})
