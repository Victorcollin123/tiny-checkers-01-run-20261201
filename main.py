import json,os,sys,urllib.request as w
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("MAKEFUN_ENV_URL is not set")
F="abcdefgh";X=[[-1]*4 for _ in range(32)];Y=[[-1]*4 for _ in range(32)]
D=((0,1),(0,1,2,3),(2,3),(0,1,2,3));A=(0,2,6,12,20,30,42,60);C=(0,1,2,3,3,2,1,0);P=[[0]*32 for _ in range(5)]
for q in range(32):
 r,f=q>>2,((q&3)<<1)|(q>>2&1)
 for d in range(4):
  a,b=(1,1,-1,-1)[d],(-1,1,-1,1)[d];x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:X[q][d]=x*4+(y>>1)
  x,y=r+2*a,f+2*b
  if 0<=x<8 and 0<=y<8:Y[q][d]=x*4+(y>>1)
 P[1][q]=100+A[r]+C[f]+(3 if r==0 else 0);P[2][q]=275+2*C[f];P[3][q]=-(100+A[7-r]+C[f]+(3 if r==7 else 0));P[4][q]=-(275+2*C[f])

N=30000;M=100000;T={};c=[0]
class O(Exception):pass
def s(q):return F[((q&3)<<1)|(q>>2&1)]+str((q>>2)+1)
def o(t):return (ord(t[1])-49)*4+((ord(t[0])-97)>>1)
def B(p):
 b=[0]*32
 for i,v in enumerate(p.split()[0]):b[i]=".bBwW".index(v)
 return b
def j(b,d,q,p,a,e,g):
 f=0
 for t in D[p-1]:
  m,n=X[q][t],Y[q][t]
  if m>=0 and n>=0 and b[n]==0 and b[m] and (b[m]-1)//2!=d:
   f=1;v=b[m];b[m]=0;b[q]=0;b[n]=p;a.append(n);e.append(m)
   if(p==1 and n>=28)or(p==3 and n<4):g.append((tuple(a),tuple(e)))
   else:j(b,d,n,p,a,e,g)
   a.pop();e.pop();b[m]=v;b[q]=p;b[n]=0
 if not f and e:g.append((tuple(a),tuple(e)))
def G(b,d):
 e=[];z=[]
 for q,p in enumerate(b):
  if p and (p-1)//2==d:
   j(b,d,q,p,[q],[],e)
   for t in D[p-1]:
    n=X[q][t]
    if n>=0 and b[n]==0:z.append(((q,n),()))
 return e or z
def V(b):return sum(P[p][q] for q,p in enumerate(b) if p)
def m(b,g):
 a,e=g;p=b[a[0]]
 for x in e:b[x]=0
 b[a[0]]=0
 if(p==1 and a[-1]>=28)or(p==3 and a[-1]<4):p=2 if p==1 else 4
 b[a[-1]]=p;return p
def u(b,g,p,z):
 a,e=g;b[a[-1]]=0;b[a[0]]=p
 for x,y in zip(e,z):b[x]=y
def Q(b,d,a,l,q):
 c[0]+=1
 if c[0]>N:raise O
 e=[]
 for x,p in enumerate(b):
  if p and (p-1)//2==d:j(b,d,x,p,[x],[],e)
 if not e:
  if not any(b[X[x][t]]==0 for x,p in enumerate(b) if p and (p-1)//2==d for t in D[p-1]):return -M
  v=V(b);return v if d==0 else -v
 v=-M
 for g in e:
  p=b[g[0][0]];z=[b[y] for y in g[1]];m(b,g)
  try:
   if q<12:r=-Q(b,1-d,-l,-a,q+1)
   else:
    x=V(b);r=x if d==1 else -x
  finally:u(b,g,p,z)
  if r>v:v=r
  if v>a:a=v
  if a>=l:break
 return v
def S(b,d,e,a,l,f,n):
 c[0]+=1
 if c[0]>N:raise O
 if e<=0:return Q(b,d,a,l,0)
 y=(bytes(b),d,n);t=T.get(y);g=None
 if t and t[0]>=e:
  g=t[3]
  if t[2]==0:return t[1]
  if t[2]==1 and t[1]<=a:return t[1]
  if t[2]==2 and t[1]>=l:return t[1]
 v=G(b,d)
 if not v:return -M+f
 v.sort(key=lambda mv:(-10000 if mv==g else 0)-sum(b[x]*25 for x in mv[1])-(500 if(b[mv[0][0]]==1 and mv[0][-1]>=28)or(b[mv[0][0]]==3 and mv[0][-1]<4)else 0))
 r=-M;w=v[0];a0=a
 for mv in v:
  p=b[mv[0][0]];z=[b[x] for x in mv[1]];m(b,mv)
  try:
   n2=0 if mv[1] else n+1
   x=0 if n2>=40 else -S(b,1-d,e-1,-l,-a,f+1,n2)
  finally:u(b,mv,p,z)
  if x>r:r=x;w=mv
  if r>a:a=r
  if a>=l:break
 x=0 if r>a0 and r<l else(1 if r<=a0 else 2)
 if len(T)>200000:T.clear()
 T[y]=(e,r,x,w)
 return r
def H(b,d,l,n):
 v=G(b,d)
 if len(v)==1:return v[0]
 z={tuple(o(t[i:i+2])for i in range(0,len(t),2))for t in l}
 v=[mv for mv in v if mv[0] in z]or v
 w=v[0];c[0]=0;r={mv:0 for mv in v}
 try:
  for e in(2,4,6,8,10,12):
   a=-M;u2={}
   for mv in sorted(v,key=lambda mv:-r[mv]):
    p=b[mv[0][0]];z2=[b[x] for x in mv[1]];m(b,mv)
    try:
     n2=0 if mv[1] else n+1
     x=0 if n2>=40 else -S(b,1-d,e-1,-M,-a,1,n2)
    finally:u(b,mv,p,z2)
    u2[mv]=x
    if x>a:a=x;w=mv
   r=u2
 except O:pass
 return w
def p(a,g):
 q=w.Request(E+a,data=json.dumps(g).encode(),headers={"content-type":"application/json"})
 try:
  with w.urlopen(q) as r:return json.load(r)
 except Exception as x:sys.exit(x)
while 1:
 g=p("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  y=g["position"].split();b=B(g["position"]);d=0 if y[1]=="b" else 1
  v=H(b,d,g["legal_moves"],int(y[2]))
  t="".join(s(q) for q in v[0])
  if t not in g["legal_moves"]:t=g["legal_moves"][0]
  g=p("/move",{"game":g["game"],"move":t})
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
