import sys,os,glob
from bisect import bisect_left
def solve(data):
    n=list(map(int,data.split()))
    if not n:return ""
    t=n[0];i=1;out=[]
    for _ in range(t):
        N=n[i];i+=1;a=n[i:i+N];i+=N;tails=[]
        for x in a:
            j=bisect_left(tails,x)
            if j==len(tails):tails.append(x)
            else:tails[j]=x
        out.append(str(len(tails)))
    return "\n".join(out)+"\n"
ins=sorted(glob.glob("/input/*.in"))
if ins:
    os.makedirs("/output",exist_ok=True)
    for p in ins:open("/output/"+os.path.basename(p)[:-3]+".out","w").write(solve(open(p).read()))
else:sys.stdout.write(solve(sys.stdin.read()))
