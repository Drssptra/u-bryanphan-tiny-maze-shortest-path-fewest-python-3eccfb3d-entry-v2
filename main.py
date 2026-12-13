import os
f,=os.listdir('/input')
a=open('/input/'+f).read().split();i=1;o=[]
for _ in[0]*int(a[0]):
 r,c=map(int,a[i:i+2]);i+=2;w=c+1
 g='#'.join(a[i:i+r])+'#'*w;i+=r
 v=s={g.index('S')};e=g.index('E');d=0
 while s and e not in s:
  s={n for p in s for n in(p-1,p+1,p-w,p+w)if g[n]!='#'}-v;v|=s;d+=1
 o+=str(d if e in s else-1),
open('/output/'+f[:-2]+'out','w').write('\n'.join(o)+'\n')
