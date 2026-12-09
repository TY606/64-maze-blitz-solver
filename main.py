import os
from collections import deque
def main():
    f=os.listdir('/input')[0]
    data=open('/input/'+f,'rb').read().split(b'\n')
    it=iter(data); t=int(next(it)); out=[]
    for _ in range(t):
        r,c=map(int,next(it).split()); rows=[next(it) for _ in range(r)]
        s=e=-1
        for i,row in enumerate(rows):
            j=row.find(83)
            if j>=0:s=i*c+j
            j=row.find(69)
            if j>=0:e=i*c+j
        grid=b''.join(rows); dist=[-1]*(r*c); dist[s]=0; dq=deque([s]); ans=-1
        while dq:
            x=dq.popleft(); d=dist[x]+1; y=x%c
            for nb in (x-c,x+c,x-1 if y else -1,x+1 if y<c-1 else -1):
                if 0<=nb<r*c and dist[nb]<0 and grid[nb]!=35:
                    if nb==e: ans=d; dq.clear(); break
                    dist[nb]=d; dq.append(nb)
        out.append(str(ans))
    os.makedirs('/output',exist_ok=True)
    open('/output/'+f[:-3]+'.out','w').write('\n'.join(out)+'\n')
main()
