import json as j,os as O,urllib.request as u
M=(1<<64)-1;A=0x0101010101010101;H=A<<7
W=[0,0,1,3,5,8,12,0];L=15000;E=10000;F=100000;MD=((7,9),(-7,-9))
a=b=c=d=e=f=g=h=i=o=0;T={};Z=[]
class AB(Exception):pass
def V(s,k,c):
 r=s>>3;f=s&7
 if k:return 5*(min(f,7-f)+min(r,7-r))-6
 v=W[r if c<1 else 7-r]
 v+=2*(2<=r<6)*(2<=f<6)-(f%7==0)
 if r==7*c:v+=int("00906090"[f^(7*c)])
 return v
def S(b,s):
 b&=M^A if s in(7,-9) else M^H;return b<<s&M if s>0 else b>>-s
def B(b):
 while b:x=b&-b;yield x.bit_length()-1;b^=x
def X(m):return"".join(chr(97+(s&7))+str(s//8+1) for s in m[0])
def C(m):return sum(100+30*k[1] for k in m[1])
def G():
 o=[];t=c|d;n=a|b|t;e2=~n
 f2=[(l-2*s,l-s,l,kg)for b2,ds,kg in((a,MD[e],0),(b,(7,9,-7,-9),1))for s in ds for l in B(S(S(b2,s)&t,s)&e2)]
 for F2,M2,L2,k in f2:
  k2=bool(d>>M2&1)
  if not k and L2>>3==7-7*e:o.append(((F2,L2),((M2,k2),),1,0));continue
  R(L2,k,c^(1<<M2)*(not k2),d^(1<<M2)*k2,n^(1<<F2)^(1<<M2)|(1<<L2),[F2,L2],[(M2,k2)],o)
 return o
def R(v,k,t,w,n,p,z2,o):
 t2=t|w;z3=0
 for s in((7,9,-7,-9) if k else MD[e]):
  l=S(S(1<<v,s)&t2,s)&~n&M
  if not l:continue
  l=l.bit_length()-1;z4=l-s;k2=bool(w>>z4&1);z3=1
  if not k and l>>3==7-7*e:o.append((tuple(p+[l]),tuple(z2+[(z4,k2)]),1,0));continue
  R(l,k,t^(1<<z4)*(not k2),w^(1<<z4)*k2,n^(1<<v)^(1<<z4)|(1<<l),p+[l],z2+[(z4,k2)],o)
 if not z3 and z2:o.append((tuple(p),tuple(z2),0,k))
def P():
 n=a|b|c|d;e2=~n
 return[((l-s,l),(),l>>3==7-7*e and not kg,kg)for b2,ds,kg in((a,MD[e],0),(b,(7,9,-7,-9),1))for s in ds for l in B(S(b2,s)&e2)]
def w(m,rv):
 global a,b,c,d,e,f,g,h,i
 p2,z2,k2=m[0],m[1],m[3]
 if rv:a,b,c,d=c,d,a,b;e^=1
 s1,t1=(p2[0],p2[-1])[::1-2*rv]
 v2=V(p2[-1],k2 or m[2],e)-V(p2[0],k2,e);w2=30*m[2]
 for s2,k3 in z2:v2+=V(s2,k3,e^(1-k3));w2+=100+30*k3
 q1=k2 or(m[2] and rv);b^=(1<<s1)*q1;a^=(1<<s1)*(1-q1)
 q2=k2 or(m[2] and not rv);b^=(1<<t1)*q2;a^=(1<<t1)*(1-q2)
 for s2,k3 in z2:d^=(1<<s2)*k3;c^=(1<<s2)*(1-k3)
 f=-f-v2;g=-g-w2;h+=len(z2)*(2*rv-1)
 if rv==0:a,b,c,d=c,d,a,b;e^=1;Z.append(i);i=(i+1)*(not z2)
 else:i=Z.pop()
def q(x,y,pl):
 global o
 o+=1
 if o>L:raise AB()
 if i>=40:return 0
 s2=f+g*(120-h)//96
 if s2>=y:return y
 if s2>x:x=s2
 z2=G()
 if not z2:return x
 z2.sort(key=C,reverse=True)
 for v in z2:
  w(v,0);r=-q(-y,-x,pl+1);w(v,1);x=max(x,r)
  if x>=y:return y
 return x
def s(d2,x,y,pl):
 global o
 o+=1
 if o>L:raise AB()
 if i>=40:return 0
 k2=(a,b,c,d,e);n2=T.get(k2);t2=None
 if n2:
  ed,ef,ev,em=n2;t2=em
  if ed>=d2 and(not ef or(ef==1 and ev>=y)or(ef==2 and ev<=x)):return ev
 if d2<1:return q(x,y,pl)
 z2=G() or P()
 if not z2:return-E+pl
 z2.sort(key=lambda m:(m==t2,C(m)),reverse=True)
 b2=-F;v2=None;oa=x
 for v in z2:
  w(v,0)
  r=-s(d2-1,-y,-x,pl+1) if v2 is None else -s(d2-1,-x-1,-x,pl+1)
  if v2 is not None and x<r<y:r=-s(d2-1,-y,-x,pl+1)
  w(v,1);x=max(x,r)
  if r>b2:b2=r;v2=v
  if x>=y:break
 T[k2]=(d2,(b2>=y)+2*(b2<=oa),b2,v2)
 return b2
def p(t):
 global a,b,c,d,e,f,g,h,i,o,T,Z
 s2,sd,qt=t.split();bd=[0,0,0,0]
 for j,ch in enumerate(s2):
  if ch!='.':bd["bBwW".find(ch)]|=1<<(2*j+(j>>2&1))
 u2,v2,w2,x2=bd
 if sd=='b':a,b,c,d=u2,v2,w2,x2;e=0
 else:a,b,c,d=w2,x2,u2,v2;e=1
 f=g=h=0
 for b2,kg,sg in((u2,0,1),(v2,1,1),(w2,0,-1),(x2,1,-1)):
  for s2 in B(b2):f+=sg*V(s2,kg,sg<0);g+=sg*(100+30*kg);h+=1
 if e>0:f=-f;g=-g
 i=int(qt);o=0;T={};Z=[]
def x(t,lg):
 global o
 p(t);z2=G() or P()
 if not z2:return lg[0]
 z2.sort(key=C,reverse=True);b2=z2[0];o=0;d2=1
 while d2<41:
  try:
   s(d2,-F,F,0);n2=T.get((a,b,c,d,e))
   if n2 and n2[3]:b2=n2[3]
   d2+=1
  except AB:break
 s2=X(b2)
 return s2 if s2 in lg else next((X(v) for v in z2 if X(v) in lg),lg[0])
z=lambda p2,o2:j.load(u.urlopen(u.Request(O.environ["MAKEFUN_ENV_URL"]+p2,j.dumps(o2).encode(),{"Content-Type":"application/json"})))
def main():
 while 1:
  g2=z("/game",{})
  if g2["status"]=="done":return
  while g2["status"]=="your_move":
   try:g2=z("/move",{"game":g2["game"],"move":x(g2["position"],g2["legal_moves"])})
   except Exception:
    try:g2=z("/move",{"game":g2["game"],"move":g2["legal_moves"][0]})
    except Exception:break
if __name__=="__main__":main()
