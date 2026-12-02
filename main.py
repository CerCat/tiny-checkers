import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
N=[F[(i%4)*2+(i//4&1)]+str(i//4+1) for i in range(32)]
MP="ENJNFFFEGKKKJMMILPPPQTTPUVVVFFFE"
KP="@FICFLICFLOILROIIORLIOLFCILFCIF@"
FA=0x0101010101010101;FH=0x8080808080808080;DA=0xAA55AA55AA55AA55
DM=((7,~FA),(9,~FH),(-7,~FH),(-9,~FA))
B2I=[-1]*64
for i in range(32):
 r=i//4;c=(i%4)*2+(r&1);B2I[r*8+c]=i
P=[0,0,0,0];Q=0;U=[];TT={};NC=0;BD=20000
MT=0;PS=0;NP=0;B=0
class AB(Exception):pass
def post(p,y):
 q=u.Request(E+p,data=json.dumps(y).encode())
 with u.urlopen(q) as r:return json.load(r)
def sh(x,d):return x<<d if d>0 else x>>-d
def pv(p,i):return ord((KP if p%2==0 else MP)[i if p<3 else 31-i])-70
def parse(t):
 global P,Q,MT,PS,NP
 a,b,c=t.split();P=[0,0,0,0];MT=0;PS=0;NP=0
 for i,ch in enumerate(a):
  p="bBwW".find(ch)+1
  if p:
   P[p-1]|=1<<(i*2+(i//4&1));NP+=1
   sg=2*(p<3)-1;MT+=sg*(100+75*(p%2==0));PS+=sg*pv(p,i)
 s=0 if b=='b' else 1;Q=int(c);return s
def jm(p,em,ek,ey,pa,cap,out,kg,s,fb,pc):
 f=False
 ds=DM if kg else (DM[:2] if s==0 else DM[2:])
 for d,mk in ds:
  mid=sh(p&mk,d)&(em|ek);land=sh(mid&mk,d)&ey if mid else 0
  if not land:continue
  f=True;li=land.bit_length()-1;pa.append(B2I[li])
  if (not kg) and (land&(255<<56*(1-s))):out.append((tuple(pa),cap|mid,True,fb,land,pc))
  else:jm(land,em&~mid,ek&~mid,(ey|p|mid)&~land,pa,cap|mid,out,kg,s,fb,pc)
  pa.pop()
 if not f and cap:out.append((tuple(pa),cap,False,fb,p,pc))
def gen(x,s):
 men=P[2*s];kg=P[2*s+1];em=P[2-2*s];ek=P[3-2*s]
 ey=~(men|kg|em|ek)&DA
 out=[];pcs=men|kg;jp=0
 for d,mk in DM:
  md=sh(pcs&mk,d)&(em|ek);ld=sh(md&mk,d)&ey;jp|=sh(ld,-2*d)&pcs
 while jp:
  p=jp&-jp;jp^=p;k=bool(p&kg)
  jm(p,em,ek,ey,[B2I[p.bit_length()-1]],0,out,k,s,p,2*s+1+k)
 if out:return out
 for j,(d,mk) in enumerate(DM):
  pc2=men|kg if (j<2)==(s==0) else kg
  ds=sh(pc2&mk,d)&ey
  if x and ds:return None
  while ds and not x:
   t=ds&-ds;ds^=t;f=sh(t,-d);mn=bool(f&men)
   out.append(((B2I[f.bit_length()-1],B2I[t.bit_length()-1]),0,mn and bool(t&(255<<56*(1-s))),f,t,2*s+2-mn))
 return out if x==0 else []
def mk(m):
 global Q,MT,PS,NP
 pa,cap,cr,fb,tb,pc=m
 U.append((P[:],Q,MT,PS,NP))
 P[pc-1]^=fb;e0=2*(pc<3);c=cap
 while c:
  cb=c&-c;c^=cb;ci=cb.bit_length()-1
  vp=e0+1+((P[e0+1]>>ci)&1);P[vp-1]^=cb
  sg=2*(vp>2)-1;MT+=sg*(100+75*(vp%2==0));PS+=sg*pv(vp,B2I[ci])
 npc=pc+1 if cr else pc;P[npc-1]|=tb
 d=pv(npc,pa[-1])-pv(pc,pa[0]);PS+=d*(2*(pc<3)-1)
 MT+=cr*75*(2*(pc<3)-1)
 NP-=cap.bit_count();Q=0 if cap else Q+1
def un():
 global Q,MT,PS,NP
 P[:],Q,MT,PS,NP=U.pop()
def qs(a,bt,pl,s):
 global NC
 NC+=1
 if NC>BD:raise AB
 if Q>=40:return 0
 ms=gen(1,s)
 if ms is None:
  v=MT+PS+MT*(24-NP)//24;return v if s==0 else -v
 if not ms:return -100000+pl
 be=-1000000
 for m in ms:
  mk(m);v=-qs(-bt,-a,pl+1,1-s);un();be=max(be,v);a=max(a,v)
  if a>=bt:break
 return be
def srch(d,a,bt,pl,s):
 global NC
 NC+=1
 if NC>BD:raise AB
 if Q>=40:return 0
 k=(P[0],P[1],P[2],P[3],s);e=TT.get(k);bm=e[3] if e else None
 if e and e[1]>=d and (e[2]==0 or (e[2]==1 and e[0]>=bt) or (e[2]==2 and e[0]<=a)):return e[0]
 if d<=0:return qs(a,bt,pl,s)
 ms=gen(0,s)
 if not ms:return -100000+pl
 ms.sort(key=lambda m:(-1000000 if m==bm else -m[1].bit_count()))
 be=-1000000;bm2=None;al=a
 for n,m in enumerate(ms):
  mk(m);v=-srch(d-1,-bt if n<1 else -al-1,-al,pl+1,1-s)
  if n and al<v<bt:v=-srch(d-1,-bt,-al,pl+1,1-s)
  un()
  if v>be:be=v;bm2=m
  al=max(al,v)
  if al>=bt:break
 TT[k]=(be,d,0 if be>a and be<bt else(1 if be>=bt else 2),bm2)
 return be
def root(t):
 global NC
 s=parse(t);lg=gen(0,s)
 if len(lg)==1:return lg[0]
 be=lg[0]
 for d in range(1,14):
  NC=0
  try:
   al=-10**9;cu=be;lg.sort(key=lambda m:m!=be)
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
  mv=root(g["position"]);t=''.join(N[x] for x in mv[0])
  g=post("/move",{"game":g["game"],"move":t if t in g["legal_moves"] else g["legal_moves"][0]})
