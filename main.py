import os,json,urllib.request
R=[i//4 for i in range(32)]
F=[2*(i%4)+(i//4&1) for i in range(32)]
ST=[[] for _ in range(32)]
JM=[[] for _ in range(32)]
for i in range(32):
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  r,f=R[i]+dr,F[i]+df
  if 0<=r<8 and 0<=f<8:
   j=r*4+(f-(r&1))//2;ST[i].append((j,dr))
   r2,f2=r+dr,f+df
   if 0<=r2<8 and 0<=f2<8: JM[i].append((j,r2*4+(f2-(r2&1))//2,dr))
class A(Exception):pass
N=[0];LIM=20000;TT={}
def cap(b,s,i,p,path,out):
 for mid,land,dr in JM[i]:
  if abs(p)==1 and dr!=s:continue
  if b[mid]*s<0 and b[land]==0:
   n=b[:];n[mid]=0;n[i]=0;n[land]=p
   if abs(p)==1 and land//4==(7 if s==1 else 0):out.append(tuple(path+[land]));continue
   k=len(out);cap(n,s,land,p,path+[land],out)
   if len(out)==k:out.append(tuple(path+[land]))
def gen(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:cap(b,s,i,p,[i],c)
 if c:return c
 q=[]
 for i,p in enumerate(b):
  if p*s>0:
   for j,dr in ST[i]:
    if abs(p)==1 and dr!=s:continue
    if b[j]==0:q.append((i,j))
 return q
def app(b,m,s):
 n=b[:];p=n[m[0]];n[m[0]]=0
 for a,z in zip(m,m[1:]):
  if abs(R[a]-R[z])==2:
   r=(R[a]+R[z])//2;f=(F[a]+F[z])//2;n[r*4+(f-(r&1))//2]=0
 if abs(p)==1 and m[-1]//4==(7 if s==1 else 0):p=2*s
 n[m[-1]]=p;return n
def E(b):
 t=0
 for i,p in enumerate(b):
  if p:
   v=175 if abs(p)==2 else 100
   if abs(p)==1:v+=(R[i] if p>0 else 7-R[i])*8+4-abs(F[i]-3)
   else:v+=3-abs(F[i]-3)+3-abs(R[i]-3)
   t+=v if p>0 else -v
 return t
def sc(b,m,s):
 v=0
 for a,z in zip(m,m[1:]):
  if abs(R[a]-R[z])==2:
   r=(R[a]+R[z])//2;f=(F[a]+F[z])//2;q=b[r*4+(f-(r&1))//2];v+=175 if abs(q)==2 else 100
 if abs(b[m[0]])==1 and m[-1]//4==(7 if s==1 else 0):v+=40
 return v
def S(b,s,d,a,be):
 N[0]+=1
 if N[0]>LIM:raise A
 k=(tuple(b),s,d);v=TT.get(k)
 if v is not None:return v
 mv=gen(b,s)
 if not mv:return -10000-d
 if d<=0:
  c=[m for m in mv if len(m)>2]
  if not c:return s*E(b)
  mv=c
 mv.sort(key=lambda m:-sc(b,m,s))
 bs=-99999
 for m in mv:
  v=-S(app(b,m,s),-s,d-1,-be,-a)
  if v>bs:bs=v
  if bs>a:a=bs
  if a>=be:break
 TT[k]=bs;return bs
def pi(x):
 r=int(x[1])-1;return r*4+(ord(x[0])-97-(r&1))//2
def sq(i):return chr(97+F[i])+str(R[i]+1)
def choose(b,s,legal):
 ms=[tuple(pi(mv[k:k+2]) for k in range(0,len(mv),2)) for mv in legal]
 best=ms[0];TT.clear()
 for d in range(1,10):
  N[0]=0
  try:
   cb=ms[0];cv=-99999
   for m in sorted(ms,key=lambda m:m!=best):
    v=-S(app(b,m,s),-s,d-1,-99999,99999)
    if v>cv:cv=v;cb=m
   best=cb
  except A:break
 return ''.join(sq(i) for i in best)
def post(p,d):
 q=urllib.request.Request(os.environ['MAKEFUN_ENV_URL']+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'})
 with urllib.request.urlopen(q) as r:return json.load(r)
def main():
 g=post('/game',{})
 while True:
  if g.get('status')=='done':break
  if g.get('status')=='over':g=post('/game',{});continue
  b=[{'b':1,'B':2,'w':-1,'W':-2,'.':0}[c] for c in g['position'].split()[0]]
  s=1 if g['colour']=='black' else -1
  g=post('/move',{'game':g['game'],'move':choose(b,s,g['legal_moves'])})
if __name__=='__main__':main()
