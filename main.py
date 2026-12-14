import os
def expand(s,o,m,p):
 f=s[0]
 if s[6]==0:
  f=(f|(f<<1)|(f>>m)|(f<<p))&s[2];s[6]=1;s[5]+=1;s[2]^=f;s[4]|=f;s[0]=f
  return s[5]+o[5]if f&o[4]else(-1 if not f else None)
 f=(f|(f>>1)|(f<<m)|(f>>p))&s[1];s[6]=0;s[5]+=1;s[1]^=f;s[3]|=f;s[0]=f
 return s[5]+o[5]if f&o[3]else(-1 if not f else None)
def main():
 t=bytearray(b"0"*256)
 for c in b".SE":t[c]=49
 tab=bytes(t);env=os.environ.get
 ind=env("MAKEFUN_INPUT_DIR","/input");outd=env("MAKEFUN_OUTPUT_DIR","/output")
 name=os.listdir(ind)[0];data=open(ind+"/"+name,"rb").read();out=[]
 nl=data.find(b"\n");total=int(data[:nl]);pos=nl+1
 for _ in range(total):
  nl=data.find(b"\n",pos);r,c=data[pos:nl].split();R=int(r);C=int(c);pos=nl+1
  if C&1:
   w=C+2;k=b"#\n".join(data[pos:pos+R*(C+1)].split(b"\n")[:R])
  else:
   w=C+1;k=data[pos:pos+R*w-1]
  pos+=R*(C+1);si=k.find(83);ei=k.find(69)
  if abs(si-ei)in(1,w):out.append(1);continue
  m=(w-1)//2;p=m+1;z=k.translate(tab)
  if si&1:z=b"0"+z;si+=1;ei+=1
  if len(z)&1:z+=b"0"
  h=len(z)//2;ob=int(z[::2],2);ow=int(z[1::2],2)
  sb=1<<(h-1-si//2);ew=ei&1;eb=1<<(h-1-ei//2)
  a=[sb,ob^sb,ow,sb,0,0,0]
  b=[eb,ob,ow^eb,0,eb,0,1]if ew else[eb,ob^eb,ow,eb,0,0,0]
  ans=None
  if R*C>=2500:
   for _ in range(4):
    ans=expand(a,b,m,p)
    if ans is None:ans=expand(b,a,m,p)
    if ans is not None:break
  if ans is None:
   f=a[0];d=a[5];ub=a[1];uw=a[2]
   if d&1:
    f=(f|(f>>1)|(f<<m)|(f>>p))&ub;d+=1
    if not f:ans=-1
    else:
     ub^=f
     if not ew and f&eb:ans=d
   while ans is None:
    f=(f|(f<<1)|(f>>m)|(f<<p))&uw;d+=1
    if not f:ans=-1;break
    uw^=f
    if ew and f&eb:ans=d;break
    f=(f|(f>>1)|(f<<m)|(f>>p))&ub;d+=1
    if not f:ans=-1;break
    ub^=f
    if not ew and f&eb:ans=d;break
  out.append(ans)
 open(outd+"/"+name.rsplit(".",1)[0]+".out","w").write("\n".join(map(str,out))+"\n")
main()
