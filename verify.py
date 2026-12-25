#!/usr/bin/env python3
"""Definition-level verifier (stdlib): enumerate a<b, c=ab/(b-a)."""
import json
data=json.load(open('results.json'))
for Ns,row in data.items():
    N=int(Ns); dele=set(row['deletions']); kept=[n for n in range(1,N+1) if n not in dele]
    assert len(kept)==row['f_lower']==N-len(dele)
    bad=0; essential=set(); triples=0
    for a in range(1,N+1):
        for b in range(a+1,N+1):
            if (a*b)%(b-a): continue
            c=(a*b)//(b-a)
            if c<=b or c>N: continue
            triples+=1
            d=[x for x in (a,b,c) if x in dele]
            if not d: bad+=1
            elif len(d)==1: essential.add(d[0])
    print(f"N={N} kept={len(kept)} deletions={len(dele)} triples={triples} forbidden in kept={bad}")
    print(f"  negative control: {len(essential)} of {len(dele)} deletions individually essential")
    assert bad==0 and len(essential)>0
print("ALL CHECKS PASS")
