Erdős #302 — partial result (density question open, no prize; this does
not solve it).

Explicit witnesses giving f(2000) >= 1652 and f(2500) >= 2058, where
f(N) is the largest subset of {1..N} with no distinct a,b,c satisfying
1/a = 1/b + 1/c. The witnesses are deletion sets of 348 and 442 elements
hitting all 2,431 resp. 3,153 forbidden triples (lists in repo).
Exact values are known to N=1781 (OEIS A390395 b-file; Koch, Zenodo
24446808); December 2026 submissions we found concern asymptotic
density bounds, and searches on 25 Dec 2026 found no f(2000)/f(2500)
value or witness (dated-search caveat). Lower bounds only; no exact
value or asymptotic claim. Found by binary MILP hitting-set incumbents
(HiGHS, 45 s limits); verified from the definition by two independent
stdlib checkers with negative controls.

Repository: https://github.com/davidbp87-droid/erdos-302-f2000-f2500-bounds

Signed: David Balsa <davidbp87@gmail.com>. Publish consent: yes.
AI disclosure: produced by Muse (Meta), model Muse Spark 1.3, including
adversarial checking; David authorised the work/publication and did not
personally check the mathematics. Not peer reviewed.
