import os,json,urllib.request
R=[i//4 for i in range(32)]
F=[2*(i%4)+(i//4&1) for i in range(32)]
V=[0,0,2,4,7,11,16,0]
A=[V[R[i]]+(3 if 2<=R[i]<=5 and 2<=F[i]<=5 else 0)-(F[i] in(0,7))+(8 if R[i]==0 and F[i] in(2,6) else 4 if R[i]==0 and F[i]==4 else 0) for i in range(32)]
K=[3*(min(F[i],7-F[i])+min(R[i],7-R[i]))-6 for i in range(32)]
SB=[[] for _ in range(32)];SW=[[] for _ in range(32)];SK=[[] for _ in range(32)]
JB=[[] for _ in range(32)];JW=[[] for _ in range(32)];JK=[[] for _ in range(32)]
for i in range(32):
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  r,f=R[i]+dr,F[i]+df
  if 0<=r<8 and 0<=f<8:
   j=r*4+(f-(r&1))//2
   if dr==1:SB[i].append(j)
   else:SW[i].append(j)
   SK[i].append(j)
   r2,f2=r+dr,f+df
   if 0<=r2<8 and 0<=f2<8:
    l=r2*4+(f2-(r2&1))//2
    if dr==1:JB[i].append((j,l))
    else:JW[i].append((j,l))
    JK[i].append((j,l))
class X(Exception):pass
N=[0];LIM=24000;TT={};KI={}
def cap(b,s,i,p,path,out,tab):
 for mid,land in tab[i]:
  if b[mid]*s<0 and b[land]==0:
   n=b[:];n[mid]=0;n[i]=0;n[land]=p
   if p==1 and land//4==7 or p==-1 and land//4==0:out.append(tuple(path+[land]));continue
   k=len(out);cap(n,s,land,p,path+[land],out,tab)
   if len(out)==k:out.append(tuple(path+[land]))
def gen(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s<=0:continue
  if p==1:cap(b,s,i,p,[i],c,JB)
  elif p==-1:cap(b,s,i,p,[i],c,JW)
  else:cap(b,s,i,p,[i],c,JK)
 if c:return c
 q=[]
 for i,p in enumerate(b):
  if p*s<=0:continue
  if p==1:t=SB[i]
  elif p==-1:t=SW[i]
  else:t=SK[i]
  for j in t:
   if b[j]==0:q.append((i,j))
 return q
def app(b,m,s):
 n=b[:];p=n[m[0]];n[m[0]]=0
 for a,z in zip(m,m[1:]):
  if abs(R[a]-R[z])==2:
   r=(R[a]+R[z])//2;f=(F[a]+F[z])//2;n[r*4+(f-(r&1))//2]=0
 if p==1 and m[-1]//4==7 or p==-1 and m[-1]//4==0:p=2*s
 n[m[-1]]=p;return n
def E(b):
 m=0;p=0;n=0
 for i,x in enumerate(b):
  if x==1:m+=100;p+=A[i];n+=1
  elif x==-1:m-=100;p-=A[31-i];n+=1
  elif x==2:m+=130;p+=K[i];n+=1
  elif x==-2:m-=130;p-=K[i];n+=1
 return m+p+int(m*(24-n)/96)
def S(b,s,d,a,be):
 N[0]+=1
 if N[0]>LIM:raise X
 k=(tuple(b),s,d);z=TT.get(k);tm=None
 if z:
  if z[0]==1:return z[1]
  if z[0]==2 and z[1]>=be:return z[1]
  if z[0]==3 and z[1]<=a:return z[1]
  tm=z[2]
 mv=gen(b,s)
 if not mv:return -10000-d
 if d<=0:
  c=[m for m in mv if len(m)>2]
  if not c:return s*E(b)
  mv=c
 o=[]
 if tm in mv:o.append(tm)
 for m in KI.get(d,()):
  if m in mv and m not in o:o.append(m)
 o+=sorted([m for m in mv if m not in o],key=lambda m:(-len(m),-(m[-1]//4 if s==1 else 7-m[-1]//4)))
 mv=o;bs=-99999;cut=0;bm=None;a0=a
 for m in mv:
  v=-S(app(b,m,s),-s,d-1,-be,-a)
  if v>bs:bs=v;bm=m
  if bs>a:a=bs
  if a>=be:
   cut=1;KI[d]=[m]+[x for x in KI.get(d,[]) if x!=m][:1];break
 TT[k]=(2 if cut else 3 if bs<=a0 else 1,bs,bm)
 return bs
def pi(x):
 r=int(x[1])-1;return r*4+(ord(x[0])-97-(r&1))//2
def sq(i):return chr(97+F[i])+str(R[i]+1)
def choose(b,s,legal):
 ms=[tuple(pi(mv[k:k+2]) for k in range(0,len(mv),2)) for mv in legal]
 if len(ms)==1:return legal[0]
 best=ms[0];TT.clear();KI.clear();N[0]=0
 for d in range(1,10):
  try:
   cb=ms[0];cv=-99999
   for m in sorted(ms,key=lambda m:m!=best):
    v=-S(app(b,m,s),-s,d-1,-99999,99999)
    if v>cv:cv=v;cb=m
   best=cb
  except X:break
 return ''.join(sq(i) for i in best)
def post(p,d):
 q=urllib.request.Request(os.environ['MAKEFUN_ENV_URL']+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'})
 with urllib.request.urlopen(q) as r:return json.load(r)
def main():
 if 'MAKEFUN_ENV_URL' not in os.environ:return
 g=post('/game',{})
 while True:
  if g.get('status')=='done':break
  if g.get('status')=='over':g=post('/game',{});continue
  b=[{'b':1,'B':2,'w':-1,'W':-2,'.':0}[c] for c in g['position'].split()[0]]
  s=1 if g['colour']=='black' else -1
  g=post('/move',{'game':g['game'],'move':choose(b,s,g['legal_moves'])})
if __name__=='__main__':main()
