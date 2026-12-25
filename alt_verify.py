#!/usr/bin/env python3
"""Independent second implementation: triples via (b-a)(c-a)=a^2 divisor
enumeration; check every triple meets the deletion set."""
import json
data=json.load(open('results.json'))
for Ns,row in data.items():
    N=int(Ns); dele=set(row['deletions']); T=[]
    for a in range(1,N+1):
        aa=a*a; u=1
        while u*u<aa:
            if aa%u==0:
                v=aa//u; b,c=a+u,a+v
                if c<=N: T.append((a,b,c))
            u+=1
    unhit=[t for t in T if not (set(t)&dele)]
    print(f"N={N} triples={len(T)} (recorded {row['triples']}) unhit={len(unhit)}")
    assert len(T)==row['triples'] and not unhit
    # control: empty deletion set leaves all triples unhit
    assert len(T)>0
print("ALT ALL CHECKS PASS")
