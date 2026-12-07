import json as J,os,urllib.request as U
V=0xF7FBFDFEF;R8=15<<32;CN=0x3198C00;C4=0x198000;BN=45000;W=10000;Z=30000;c=int.bit_count
B={1<<(i+(i+4>>3)):'abcdefgh'[(i&3)*2+(i>>2&1)]+str(i//4+1)for i in range(32)};I=[*B]
TT={};HS={};GID=None;S=lambda x,d:x<<d if d>0 else x>>-d
A=lambda v,y:v+y if v>9000 else(v-y if v<-9000 else v)
def P(p):
 a,s,n=p.split();bp=wp=k=0
 for b,x in zip(I,a):bp|=b*(x in'bB');wp|=b*(x in'wW');k|=b*(x in'BW')
 return(bp,wp,k,0,int(n))if s=='b'else(wp,bp,k,1,int(n))
def C(m,o,k,s):
 e=V^(m|o);mk=m&k;jm=((((e>>4)&o)>>4)|(((e>>5)&o)>>5))&(mk if s else m)|((((e<<4)&o)<<4)|(((e<<5)&o)<<5))&(m if s else mk)
 if not jm:return[]
 cr,md=(15,(-4,-5))if s else(R8,(4,5));out=[]
 while jm:
  b=jm&-jm;jm^=b;ik=mk&b;bm=m^b;e0=e|b;ds=(4,5,-4,-5)if ik else md
  def dfs(q,co,ck,n,pt):
   f=0
   for d in ds:
    mb=S(q,d);db=S(mb,d)
    if co&mb and e0&db:
     f=1;no=co^mb;nk=ck&~mb;npt=pt+(db,)
     if not ik and db&cr:out.append((no,bm|db,nk|db,n+1,1,npt))
     else:dfs(db,no,nk,n+1,npt)
   if not f and n:out.append((co,bm|q,ck|q if ik else ck,n,0,pt))
  dfs(b,o,k^b if ik else k,0,(b,))
 return out
def Q(m,o,k,s):
 e=V^(m|o);mk=m&k;out=[];cr=15 if s else R8
 for d in(4,5,-4,-5):
  g=S(e,-d)&(m if(d>0)^s else mk)
  while g:b=g&-g;g^=b;db=S(b,d);ik=mk&b;c2=(not ik)*(db&cr>0);out.append((o,m^b^db,k^b^db if ik else k|db*c2,0,c2,(b,db)))
 return out
def H(m,o,k,s):e=V^(m|o);return((e>>4|e>>5)&(m&k if s else m))|((e<<4|e<<5)&(m if s else m&k))
def E(m,o,k,s,n):
 b,w=(o,m)if s else(m,o);M=b&~k;K=b&k;N=w&~k;L=w&k;q=100*(c(M)-c(N))+135*(c(K)-c(L));z=q;e=V^(b|w);bf=b<<4|b<<5;wf=w>>4|w>>5
 if N:z+=c(M&15)*8+c(M&6)*4+10*(M&10==10)
 if M:z-=c(N&R8)*8+c(N&(6<<32))*4+10*(N&(5<<32)==5<<32)
 z+=c(M&0x7F800000)*14+c(M&(15<<27))*12-c(N&8160)*14-c(N&480)*12+(c(M&0x3FC000)-c(N&0x3FC000))*6+(c(M&CN)-c(N&CN))*5+(c(M&C4)-c(N&C4))*4+(c(K&CN)-c(L&CN))*12+(c(K&C4)-c(L&C4))*8-(c(K&0x80C060301)-c(L&0x80C060301))*10+(c(M&bf)-c(N&wf)+c((bf|K>>4|K>>5)&e)-c((wf|L<<4|L<<5)&e))*3
 t=c(b|w);z+=q*(24-t)>>6
 if t<=8 and q:
  u,v,g=(K,w,1)if q>0 else(L,b,-1)
  for _ in 0,1,2:u|=(u<<4|u<<5|u>>4|u>>5)&V
  z+=g*c(u&v)*5
 if n>23:z=z*(42-n)//18
 return-z if s else z
def M(pos,pl=0,gid=None,bn=BN):
 global GID
 if gid!=GID:GID=gid;TT.clear();HS.clear()
 if len(TT)>2e5:TT.clear()
 me,op,k,s,nc=P(pos);rm=C(me,op,k,s)or Q(me,op,k,s)
 if not rm:return 0
 if len(rm)==1:return''.join(B[b]for b in rm[0][5])
 bg=bn>>((pl>140)+(pl>220));nd=ab=rmv=0
 def F(m,o,k,s,n,d,a,b,y):
  nonlocal nd,ab,rmv
  if n>39:return 0
  if not m:return y-W
  if pl+y>399:return 0 if C(m,o,k,s)or H(m,o,k,s)else y-W
  nd+=1
  if nd>=bg:ab=1;return 0
  ky=(m,o,k,s,n*(n>25));en=TT.get(ky);tm=0
  if en:
   ed,es,ef,tm=en
   if y and ed>=d:
    es=A(es,-y)
    if not ef or(ef==1 and es>=b)or(ef>1 and es<=a):return es
  mc=C(m,o,k,s);ic=bool(mc)
  if not ic:
   if d<1:return E(m,o,k,s,n)if H(m,o,k,s)else y-W
   mc=Q(m,o,k,s)
   if not mc:return y-W
  ndp=0 if d<1 else(d if len(mc)==1 and y<20 else d-1)
  if len(mc)>1:mc.sort(key=lambda r:-1e9 if(r[0],r[1])==tm else-r[3]*1e5-r[4]*5e4-HS.get((s,m^r[1]),0))
  oa=a;bs=-Z;bs2=bp=0;nn=0 if ic else n+1
  for i,(nm,no,nk,_,cr,pt)in enumerate(mc):
   sg=(nm,no);v=-F(nm,no,nk,s^1,nn,ndp,-a-1 if i else-b,-a,y+1)
   if not ab and i and a<v<b:v=-F(nm,no,nk,s^1,nn,ndp,-b,-a,y+1)
   if ab:return 0
   if v>bs:
    bs=v;bs2=sg;bp=pt
    if v>a:
     a=v
     if a>=b:
      if not ic and not cr:hk=(s,m^no);HS[hk]=HS.get(hk,0)+d*d
      break
  TT[ky]=(d,A(bs,y),0 if oa<bs<b else(1 if bs>=b else 2),bs2)
  if not y:rmv=bp
  return bs
 bsg=rm[0][5]
 for d in range(1,25):
  ab=0;v=F(me,op,k,s,nc,d,-Z,Z,0)
  if ab:break
  bsg=rmv
  if abs(v)>9000:break
 return''.join(B[b]for b in bsg)
if __name__=='__main__':
 u=os.environ['MAKEFUN_ENV_URL'];hd={'Content-Type':'application/json'};P2=lambda t,d:J.loads(U.urlopen(U.Request(u+t,J.dumps(d).encode(),hd)).read());s=P2('/game',{})
 while s['status']!='done':s=P2('/move',{'game':s['game'],'move':M(s['position'],s['plies'],s['game'])})if s['status']=='your_move'else P2('/game',{})
