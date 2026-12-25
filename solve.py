import time,sys,json
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix
import numpy as np
def triples(N):
    T=[]
    for a in range(1,N+1):
        aa=a*a;u=1
        while u*u<aa:
            if aa%u==0:
                v=aa//u;b,c=a+u,a+v
                if c<=N:T.append((a,b,c))
            u+=1
    return T
out={}
for N in [2000,2500]:
    T=triples(N);A=lil_matrix((len(T),N),dtype=float)
    for i,(a,b,c) in enumerate(T):A[i,a-1]=1;A[i,b-1]=1;A[i,c-1]=1
    t0=time.time()
    res=milp(c=np.ones(N),integrality=np.ones(N),bounds=Bounds(0,1),
        constraints=LinearConstraint(A.tocsr(),lb=np.ones(len(T)),ub=np.inf),
        options={'time_limit':45,'mip_rel_gap':0})
    dele=[i+1 for i,x in enumerate(res.x) if x>0.5]
    print(N,'triples',len(T),'deletions',len(dele),'f>=',N-len(dele),'dualbound',getattr(res,'mip_dual_bound',None),'t',round(time.time()-t0,1),flush=True)
    out[str(N)]={'triples':len(T),'deletions':dele,'f_lower':N-len(dele)}
json.dump(out,open('/home/hatch/workspace/erdos-research/publish-302/results.json','w'),indent=1)
