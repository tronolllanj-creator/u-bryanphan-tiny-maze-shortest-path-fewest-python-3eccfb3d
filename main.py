from glob import*
for p in glob('/input/*'):
 i=open(p).read().split();c=1
 o=open('/output/'+p[7:-2]+'out','w')
 while c<len(i):
  R,C=int(i[c]),int(i[c+1]);w=C+1;m="#"*w+'#'.join(i[c+2:c+2+R])+'#'*w;S,E=m.find('S'),m.find('E');f={S};s={0};d=0
  while f and E not in f:s|=f;f={n for x in f for n in(x+1,x-1,x+w,x-w)if m[n]!='#'and n not in s};d+=1
  print(d if E in f else-1,file=o);c+=2+R