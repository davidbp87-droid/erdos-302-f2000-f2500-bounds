# Erdős Problem #302 — explicit lower bounds f(2000) ≥ 1652, f(2500) ≥ 2058 (finite partial result)

## Problem
f(N) is the largest size of A ⊆ {1, …, N} with no distinct a, b, c in A
satisfying 1/a = 1/b + 1/c. Estimate f(N); in particular is
f(N) = (1/2 + o(1))N? The second question is answered no (Cambie:
liminf f(N)/N ≥ 5/8); the exact density remains open.

## Prior state (checked 25 December 2026)
- Exact values f(N) for N ≤ 1781: OEIS A390395 b-file (1,781 terms),
  from Koch's dataset "Exact values for Erdős problem 302 through
  N = 1,781" (Zenodo 24446808, 22 November 2026). A verified
  Erdős Problem a Day submission (28azbq, 22 December 2026) recertified
  values up to N = 1000 and confirmed they are not new.
- December 2026 claims concern asymptotic density bounds (conditional
  limsup ≤ 0.8275…, lower-bound constant improvements), not exact or
  explicit finite values beyond N = 1781. Searches on 25 December 2026
  (erdosproblemaday #302 submissions, Zenodo/DataCite-style web
  searches, OEIS A390395) found no f(2000) or f(2500) value or explicit
  witness. Dated search result, not a priority proof.

## Result (partial, finite)
Explicit deletion sets (results.json) hitting every forbidden triple
in {1, …, N}:

| N | forbidden triples | deletions | conclusion |
|---|---|---|---|
| 2000 | 2,431 | 348 | f(2000) ≥ 1652 |
| 2500 | 3,153 | 442 | f(2500) ≥ 2058 |

These are lower bounds only. No exact value, no asymptotic claim, and
no prize is claimed (none recorded in the sources checked). For
context only (not certified, not claimed): the MILP solver's dual
bounds at the time limit were 332 and 416 deletions, suggesting the
true values lie within roughly 16 and 26 of these bounds.

## Method
Minimum deletions = minimum hitting set of the forbidden triples
(a, b, c), a < b < c, bc = a(b + c), enumerated via (b−a)(c−a) = a².
Solved as a binary MILP (SciPy/HiGHS, `solve.py`, nice -n 10, 45 s time
limit per N); the incumbents above are the witnesses. The claim rests
only on the explicit deletion sets, not on solver optimality.

## Verification
- `verify.py` (stdlib): brute-force check from the definition that the
  kept set contains no forbidden triple; negative control: restoring
  individually essential deletions recreates triples.
- `alt_verify.py`: independent second implementation enumerating
  triples by the divisor method and checking each meets the deletion
  set; triple counts match the recorded 2,431 / 3,153.
- `run.sh` runs both; also run from a clean copy before publication.
