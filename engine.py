import json,os,random
import urllib.request as U
E=os.environ.get("MAKEFUN_ENV_URL","")
V=(0,100,320,330,500,950,0,0)
VS=V[:6]+(20000,)
KN=(14,31,33,18,-14,-31,-33,-18)
DG=(15,17,-15,-17)
ST=(1,16,-1,-16)
PRO=(5,2,4,3)
MT,IN,BD=100000,101000,110000
_r=random.Random(987123)
Z=[[_r.getrandbits(64) for _ in range(15)] for _ in range(128)]
ZS=_r.getrandbits(64)
ZC=[_r.getrandbits(64) for _ in range(16)]
ZE=[_r.getrandbits(64) for _ in range(128)]
SQ=[r*16+f for r in range(8) for f in range(8)]
B=[0]*128
T=0
C=0
ep=-1
H=0
K=[4,116]
UD=[]
TT={}
KL=[[0,0] for _ in range(512)]
HS=[0]*16384
RC={}
nd=0
stp=False
PS=0
NM=[0,0]
PM=[0,0]
RM=[0,0]
BM=[0,0]
ML=[None,PM,None,BM,RM,None,None]
CM=[15]*128
CM[4],CM[116],CM[0],CM[7],CM[112],CM[119]=12,3,13,14,7,11
def _pv(p,sq):
 t,us=p&7,(p&8)>>3
 f,r=sq&7,sq>>4
 rr=7-r if us else r
 c=(f if f<4 else 7-f)+(r if r<4 else 7-r)
 v=V[t]+(0,(0,0,2,6,14,28,50,0)[rr],5*c,3*c,12 if rr==6 else 0,c,0,0)[t]
 return -v if us else v
PV=[[_pv(p,s) if not s&0x88 else 0 for s in range(128)] for p in range(15)]
FM=[sum(1<<(r*16+f) for r in range(8)) for f in range(8)]
FA=[FM[f]|(FM[f-1] if f else 0)|(FM[f+1] if f<7 else 0) for f in range(8)]
KA=[0]*128
for _s in SQ:
 for _d in (1,15,16,17,-1,-15,-16,-17):
  _u=_s+_d
  if not _u&0x88:KA[_s]|=1<<_u
def leaps(s,by,rm):
 res=[]
 for ds,pc in ((((15,17) if by else (-15,-17)),1),(KN,2),(DG+ST,6)):
  for d in ds:
   u=s+d
   if not u&0x88 and B[u]==by+pc and u not in rm:res.append(u)
 return res
def at(s,by):
 if leaps(s,by,()):return True
 for ds,ty in ((DG,3),(ST,4)):
  for d in ds:
   t=s+d
   while not t&0x88:
    p=B[t]
    if p:
     if (p&8)==by and (p&7) in (ty,5):return True
     break
    t+=d
 return False
def gen(cap=False):
 ms=[]
 A=ms.append
 us=T
 for s in SQ:
  p=B[s]
  if not p or (p&8)!=us:continue
  t=p&7
  if t==1:
   fwd=-16 if us else 16
   pr=0 if us else 7
   for d in (fwd,fwd-1,fwd+1):
    u=s+d
    if u&0x88:continue
    q=B[u]
    if d==fwd:
     if q:continue
     if u//16==pr:
      for x in PRO:A(s|u<<7|x<<14)
     elif not cap:
      A(s|u<<7)
      if s//16==(6 if us else 1) and not B[s+2*fwd]:A(s|(s+2*fwd)<<7)
    elif (q and (q&8)!=us) or u==ep:
     if u//16==pr:
      for x in PRO:A(s|u<<7|x<<14)
     else:A(s|u<<7)
  else:
   for d in (KN if t==2 else DG if t==3 else ST if t==4 else DG+ST):
    u=s+d
    while not u&0x88:
     q=B[u]
     if not q:
      if not cap:A(s|u<<7)
     else:
      if (q&8)!=us:A(s|u<<7)
      break
     if t in (2,6):break
     u+=d
 if not cap:
  base=116 if us else 4
  for bit,dd in (((4,1),(8,-1)) if us else ((1,1),(2,-1))):
   if C&bit and not B[base+dd] and not B[base+2*dd] and (dd>0 or not B[base+3*dd]) and not at(base,us^8) and not at(base+dd,us^8) and not at(base+2*dd,us^8):A(base|(base+2*dd)<<7)
 return ms
def hp(sq,p,d):
 global H,PS
 H^=Z[sq][p]
 PS+=d*PV[p][sq]
def make(m):
 global T,C,ep,H,PS
 f,t,pr=m&127,(m>>7)&127,m>>14
 p,us,cap,csq=B[f],T,B[t],-1
 if (p&7)==1 and t==ep and not cap and (f&7)!=(t&7):
  csq=t+16 if us else t-16
  cap=B[csq]
 UD.append((m,cap,C,ep,H,csq,PS,NM[:],PM[:],RM[:],BM[:]))
 ui=us>>3
 H^=ZC[C]
 if ep>=0:H^=ZE[ep]
 cq=csq if csq>=0 else t
 if cap:
  hp(cq,cap,-1)
  ci,ct=(cap&8)>>3,cap&7
  mq=ML[ct]
  if mq:mq[ci]&=~(1<<cq)
  if 1<ct<6:NM[ci]-=V[ct]
  if csq>=0:B[csq]=0
 B[f]=0
 hp(f,p,-1)
 pt=p&7
 mq=ML[pt]
 if mq:mq[ui]&=~(1<<f)
 np=us+pr if pr else p
 B[t]=np
 hp(t,np,1)
 if pr:mq=ML[pr]
 if mq:mq[ui]|=1<<t
 if pr:NM[ui]+=V[pr]
 if pt==6:
  K[ui]=t
  dd=t-f
  if dd in (2,-2):
   rf,rt=(f+3,f+1) if dd==2 else (f-4,f-1)
   B[rf]=0;B[rt]=us+4
   hp(rf,us+4,-1);hp(rt,us+4,1)
   RM[ui]&=~(1<<rf);RM[ui]|=1<<rt
 C&=CM[f]&CM[t]
 ep=-1
 if pt==1 and abs(t-f)==32:ep=(t+f)>>1
 H^=ZC[C]
 if ep>=0:H^=ZE[ep]
 H^=ZS
 T^=8
 RC[H]=RC.get(H,0)+1
def unmake():
 global T,C,ep,H,PS
 RC[H]=RC.get(H,1)-1
 u=UD.pop()
 m,cap,C,ep,H,csq=u[:6]
 PS=u[6]
 NM[:]=u[7];PM[:]=u[8];RM[:]=u[9];BM[:]=u[10]
 T^=8
 us=T
 f,t,pr=m&127,(m>>7)&127,m>>14
 p=B[t]
 if pr:p=us+1
 B[f]=p
 B[t]=0
 if (p&7)==6:
  K[us>>3]=f
  dd=t-f
  if dd in (2,-2):
   rf,rt=(f+3,f+1) if dd==2 else (f-4,f-1)
   B[rf]=B[rt];B[rt]=0
 if cap:B[csq if csq>=0 else t]=cap
def ev():
 s=PS
 s+=30*((BM[0].bit_count()>=2)-(BM[1].bit_count()>=2))
 for us in (0,1):
  own,foe=PM[us],PM[us^1]
  sign=-1 if us else 1
  mm=own
  while mm:
   sq=(mm&-mm).bit_length()-1
   mm&=mm-1
   f,r=sq&7,sq>>4
   if (own&FM[f]).bit_count()>1:s-=sign*9
   if not own&FA[f]&~FM[f]:s-=sign*10
   msk=(1<<r*16)-1 if us else ~((1<<(r+1)*16)-1)
   if not foe&FA[f]&msk:s+=sign*(8+4*(7-r if us else r))
  mm=RM[us]
  while mm:
   sq=(mm&-mm).bit_length()-1
   mm&=mm-1
   f=sq&7
   if not own&FM[f] and not foe&FM[f]:s+=sign*14
   elif not own&FM[f]:s+=sign*7
  sq=K[us]
  f,r=sq&7,sq>>4
  c=(f if f<4 else 7-f)+(r if r<4 else 7-r)
  if NM[0]+NM[1]>1300:kv=-7*c+9*(PM[us]&KA[sq]).bit_count()
  else:kv=6*c
  s+=-kv if us else kv
 return s
def vt_of(m):
 t=(m>>7)&127
 cap=B[t]
 if cap:return cap&7
 return 1 if (B[m&127]&7)==1 and t==ep and (m&7)!=(t&7) else 0
def od(ms,ply,ttm=0):
 def sc(m):
  if m==ttm:return 1<<30
  vt=vt_of(m)
  s=HS[m&16383]
  if vt:s+=(1<<24)+V[vt]*32-(B[m&127]&7)
  elif m>>14:s+=(1<<24)+V[m>>14]*32
  s+=((1<<22)-(m==KL[ply][1]))*(m in KL[ply])
  return s
 ms.sort(key=sc,reverse=True)
 return ms
def att(s,by,rm):
 res=leaps(s,by,rm)
 for ds,tys in ((DG,(3,5)),(ST,(4,5))):
  for d in ds:
   u=s+d
   while not u&0x88:
    if u in rm:u+=d;continue
    p=B[u]
    if p:
     if (p&8)==by and (p&7) in tys:res.append(u)
     break
    u+=d
 return res
def see(m):
 f,t=m&127,(m>>7)&127
 vic=B[t]
 if not vic:
  if (B[f]&7)==1 and t==ep and (f&7)!=(t&7):vic=(T^8)+1
  else:return 0
 rm={f}
 g=[VS[vic&7]]
 cur=VS[m>>14] if m>>14 else VS[B[f]&7]
 side=T^8
 while True:
  cd=att(t,side,rm)
  if not cd:break
  u=min(cd,key=lambda x:VS[B[x]&7])
  rm.add(u)
  g.append(cur-g[-1])
  cur=VS[B[u]&7]
  side^=8
 while len(g)>1:
  x=g.pop()
  g[-1]=-max(-g[-1],x)
 return g[0]
def qs(a,b,ply):
 global nd,stp
 nd+=1
 if stp or nd>=BD:stp=True;return 0
 ic=at(K[T>>3],T^8)
 if ic:
  best,ms=-MT+ply,gen()
 else:
  best=-ev() if T else ev()
  if best>=b:return best
  if best>a:a=best
  ms=gen(True)
 for m in od(ms,ply):
  if not ic:
   pr=m>>14
   if pr in (3,4):continue
   vt=vt_of(m)
   if vt and not pr:
    if see(m)<0:continue
    if best+V[vt]+150<=a:continue
  make(m)
  if at(K[1-(T>>3)],T):unmake();continue
  s=-qs(-b,-a,ply+1)
  unmake()
  if stp:return 0
  if s>best:best=s
  if s>a:
   a=s
   if a>=b:break
 return best
def search(d,a,b,ply,nn=False):
 global nd,stp,T,ep,H
 nd+=1
 if stp or nd>=BD:stp=True;return 0
 if ply and RC.get(H,0)>=2:return 0
 ic=at(K[T>>3],T^8)
 if ic and ply<100:d+=1
 if d<=0:return qs(a,b,ply)
 tt=TT.get(H)
 ttm=0
 if tt:
  ttm=tt[3]
  if tt[0]>=d and (tt[1]==0 or tt[1]==1 and tt[2]>=b or tt[1]==2 and tt[2]<=a):return tt[2]
 if not ic and not nn and d>=3 and NM[T>>3]>0 and (-ev() if T else ev())>=b:
  oep,oh=ep,H
  if ep>=0:H^=ZE[ep]
  ep=-1
  H^=ZS
  T^=8
  RC[H]=RC.get(H,0)+1
  s=-search(d-3,-b,-b+1,ply+1,True)
  RC[H]=RC.get(H,1)-1
  T^=8
  ep,H=oep,oh
  if stp:return 0
  if s>=b:return s
 a0,best,bm,n=a,-IN,0,0
 for m in od(gen(),ply,ttm):
  q=not vt_of(m) and not (m>>14)
  make(m)
  if at(K[1-(T>>3)],T):unmake();continue
  n+=1
  if n==1:s=-search(d-1,-b,-a,ply+1)
  else:
   red=1 if d>=3 and n>3 and q and not ic else 0
   s=-search(d-1-red,-a-1,-a,ply+1)
   if red and s>a:s=-search(d-1,-a-1,-a,ply+1)
   if a<s<b:s=-search(d-1,-b,-a,ply+1)
  unmake()
  if stp:return 0
  if s>best:best,bm=s,m
  if s>a:
   a=s
   if a>=b:
    if q:
     if m!=KL[ply][0]:KL[ply][1]=KL[ply][0];KL[ply][0]=m
     HS[m&16383]+=d*d
    break
 if not n:return -MT+ply if ic else 0
 TT[H]=(d,2 if best<=a0 else 1 if best>=b else 0,best,bm)
 return best
def think():
 global nd,stp
 ms=[m for m in gen() if not (make(m),at(K[1-(T>>3)],T),unmake())[1]]
 if len(ms)==1:return ms[0]
 S=dict.fromkeys(ms,0)
 best,nd,stp,d=ms[0],0,False,1
 while d<=80 and not stp:
  fb=nd
  al,rb,rbest=-IN,-IN,best
  for m in sorted(ms,key=lambda x:-S[x]):
   make(m)
   s=-search(d-1,-IN,-al,1)
   unmake()
   if stp:break
   S[m]=s
   if s>rb:rb,rbest=s,m
   if s>al:al=s
  if stp:break
  best=rbest
  if (nd-fb)*3>BD-nd:break
  d+=1
 return best
def sq_of(u):
 return (int(u[1])-1)*16+ord(u[0])-97
def uci_of(m):
 f,t=m&127,(m>>7)&127
 u=chr(97+(f&7))+str(f//16+1)+chr(97+(t&7))+str(t//16+1)
 return u+"nbrq"[(m>>14)-2] if m>>14 else u
def setup(g):
 global T,C,ep,H,PS
 B[:]=[0]*128
 parts=g["start_fen"].split()
 sq=112
 for ch in parts[0]:
  if ch=="/":sq-=24
  elif ch.isdigit():sq+=int(ch)
  else:
   p="pnbrqk".index(ch.lower())+1+(8 if ch.islower() else 0)
   B[sq]=p
   if (p&7)==6:K[(p&8)>>3]=sq
   sq+=1
 T=0 if parts[1]=="w" else 8
 C=0
 for i,ch in enumerate("KQkq"):
  if ch in parts[2]:C|=1<<i
 ep=sq_of(parts[3]) if parts[3]!="-" else -1
 H=0
 PS=0
 NM[:]=PM[:]=RM[:]=BM[:]=[0,0]
 for sq in SQ:
  p=B[sq]
  if not p:continue
  H^=Z[sq][p]
  PS+=PV[p][sq]
  t,ui=p&7,(p&8)>>3
  mq=ML[t]
  if mq:mq[ui]|=1<<sq
  if 1<t<6:NM[ui]+=V[t]
 H^=ZC[C]
 if ep>=0:H^=ZE[ep]
 if T:H^=ZS
 RC.clear()
 RC[H]=1
 for u in g["moves"]:
  m=sq_of(u[:2])|sq_of(u[2:4])<<7
  if len(u)>4:m|={"n":2,"b":3,"r":4,"q":5}[u[4]]<<14
  make(m)
 del UD[:]
def post(pa,bo):
 req=U.Request(E+pa,data=json.dumps(bo).encode(),headers={"content-type":"application/json"})
 return json.loads(U.urlopen(req).read())
def main():
 while True:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   setup(g)
   if len(TT)>250000:TT.clear()
   u=uci_of(think())
   if u not in g["legal_moves"]:u=g["legal_moves"][0]
   g=post("/move",{"game":g["game"],"move":u})
if __name__=="__main__":
 main()
