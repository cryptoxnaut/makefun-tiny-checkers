import json,os,urllib.request as I
X=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)]
for q in range(32):
 r,f=q>>2,(q&3)*2+(q>>2&1)
 for d in range(4):
  a=1 if d<2 else-1;b=-1 if d%2==0 else 1;x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:X[q][d]=x*4+y//2
  x,y=r+2*a,f+2*b
  if 0<=x<8 and 0<=y<8:J[q][d]=x*4+y//2
P=[0]*32;W=[0]*32
for q in range(32):
 r,f=q>>2,(q&3)*2+(q>>2&1);v=r*(r+1)//2+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(f in(0,7))
 if r==0:v+=8 if f in(2,6)else 4 if f==4 else 0
 P[q]=v;W[q]=3*(min(f,7-f)+min(r,7-r))-6
def N(q):return chr(97+(q&3)*2+(q>>2&1))+str(q//4+1)
def D(q,g,o,t,n,h,z,s):
 l=0 if g or s==0 else 2;m=3 if g or s else 1;f=0
 for d in range(l,m+1):
  y=J[q][d]
  if y<0 or o>>y&1:continue
  e=X[q][d]
  if not t>>e&1:continue
  f=1;c=n|1<<e
  if not g and(y>27 if s==0 else y<4):z.append((h+(y,),c,1))
  else:D(y,g,o^1<<e,t^1<<e,c,h+(y,),z,s)
 if not f and n:z.append((h,n,0))
def C(b,k,w,x,s):
 u,v=(b,k)if s==0 else(w,x);o=b|k|w|x;p=u|v;t=o^p;z=[]
 while p:
  l=p&-p;q=l.bit_length()-1;p^=l;D(q,(v>>q)&1,o^l,t,0,(q,),z,s)
 return z
def G(b,k,w,x,s):
 u,v=(b,k)if s==0 else(w,x);o=b|k|w|x;t=o^(u|v);p=u|v;z=[];c=0
 while p:
  l=p&-p;q=l.bit_length()-1;p^=l;g=(v>>q)&1;a=0 if g or s==0 else 2;d=3 if g or s else 1
  for e in range(a,d+1):
   h=X[q][e];y=J[q][e]
   if h>=0 and not o>>h&1:z.append(((q,h),0,not g and(h>27 if s==0 else h<4)))
   if y>=0 and not o>>y&1 and t>>h&1:c=1
 if c:return C(b,k,w,x,s)
 return z
def V(b,k,w,x):
 m=0;n=0;o=b|k|w|x;c=o.bit_count()
 while o:
  l=o&-o;q=l.bit_length()-1;o^=l
  if b>>q&1:m+=100;n+=P[q]
  elif k>>q&1:m+=200;n+=W[q]
  elif w>>q&1:m-=100;n-=P[31-q]
  else:m-=200;n-=W[31-q]
 return m+n+m*(24-c)//96
def M(b,k,w,x,s,v):
 h,t,c=v;a,e=h[0],h[-1]
 if s==0:
  w&=~t;x&=~t
  if k>>a&1:return b,k&~(1<<a)|1<<e,w,x
  if c:return b&~(1<<a),k|1<<e,w,x
  return b&~(1<<a)|1<<e,k,w,x
 b&=~t;k&=~t
 if x>>a&1:return b,k,w,x&~(1<<a)|1<<e
 if c:return b,k,w&~(1<<a),x|1<<e
 return b,k,w&~(1<<a)|1<<e,x
class A(Exception):pass
T={};n=[0];B=30000
def F(b,k,w,x,s,al,be,p,q,g):
 n[0]+=1
 if n[0]>B:raise A
 if g+p>399:return 0
 v=V(b,k,w,x)
 if s:v=-v
 if v>=be:return be
 if v>al:al=v
 z=G(b,k,w,x,s)
 if not z:return-100000+p
 if not z[0][1]:return al
 for m in z:
  d=M(b,k,w,x,s,m);r=-F(d[0],d[1],d[2],d[3],s^1,-be,-al,p+1,0,g)
  if r>al:
   al=r
   if al>=be:return be
 return al
def S(b,k,w,x,s,d,al,be,p,q,g):
 n[0]+=1
 if n[0]>B:raise A
 if q>39 or g+p>399:return 0
 y=(b,k,w,x,s,q);e=T.get(y);t=e[3] if e else None
 if e and e[0]>=d and abs(e[2])<99900:
  r=e[2]
  if e[1]==1:return r
  if e[1]==2:al=max(al,r)
  elif e[1]==3:be=min(be,r)
  if al>=be:return r
 if d<=0:return F(b,k,w,x,s,al,be,p,q,g)
 z=G(b,k,w,x,s)
 if not z:return-100000+p
 z.sort(key=lambda m:(0 if t and m[0]==t[0] and m[1]==t[1] else 1,-m[1].bit_count()))
 a0=al;u=-100001;v=None
 for m in z:
  d2=M(b,k,w,x,s,m);r=-S(d2[0],d2[1],d2[2],d2[3],s^1,d-1,-be,-al,p+1,0 if m[1] else q+1,g)
  if r>u:u=r;v=m
  if r>al:
   al=r
   if al>=be:break
 if abs(u)<99900:T[y]=(d,2 if u>=be else 3 if u<=a0 else 1,u,v)
 return u
def R(b,k,w,x,s,q,g):
 z=G(b,k,w,x,s)
 if len(z)==1:return z[0]
 n[0]=0;v=z[0];y=(b,k,w,x,s,q)
 for d in range(1,15):
  try:S(b,k,w,x,s,d,-100001,100001,0,q,g)
  except A:break
  e=T.get(y)
  if e and e[3]:v=e[3]
 return v
U=os.environ["MAKEFUN_ENV_URL"]
def O(p,b):
 q=I.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with I.urlopen(q)as r:return json.load(r)
 except Exception:return 0
def Q(t):
 a=t.split();b=c=d=e=0
 for i,h in enumerate(a[0]):
  if h=='b':b|=1<<i
  elif h=='B':c|=1<<i
  elif h=='w':d|=1<<i
  elif h=='W':e|=1<<i
 return b,c,d,e,0 if a[1]=='b' else 1,int(a[2])
while 1:
 g=O("/game",{})
 if not g:raise SystemExit(1)
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b,k,w,x,s,q=Q(g["position"]);m=R(b,k,w,x,s,q,g.get("plies",3));t="".join(N(y)for y in m[0]);L=g["legal_moves"]
  if t not in L:t=L[0]
  h=O("/move",{"game":g["game"],"move":t})
  if not h:
   h=O("/move",{"game":g["game"],"move":L[0]})
   if not h:raise SystemExit(1)
  g=h
