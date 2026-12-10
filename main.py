import os,bisect as b
p=os.listdir('/input')[0]
g=map(int,open('/input/'+p).read().split())
s=''
for _ in' '*next(g):
 d=[]
 for _ in' '*next(g):
  j=b.bisect_left(d,v:=next(g));d[j:j+1]=[v]
 s+=f'{len(d)}\n'
open('/output/'+p[:-2]+'out','w').write(s)