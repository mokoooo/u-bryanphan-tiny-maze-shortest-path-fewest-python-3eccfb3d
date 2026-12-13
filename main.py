import os;os.umask(0);n,=os.listdir('/input');t=iter(open('/input/'+n).read().split()[1:]);p=open(f'/output/{n[:-2]}out','w').write
for r in t:
 w=int(next(t))+1;g='#'*w+'#'.join(map(next,[t]*int(r)))+'#'*w;e=g.find('E');f=v={g.find('S')};d=0
 while f and e not in f:f={y for x in f for y in(x-1,x+1,x-w,x+w)if g[y]!='#'}-v;v|=f;d+=1
 p(f'{d*(e in f)or-1}\n')