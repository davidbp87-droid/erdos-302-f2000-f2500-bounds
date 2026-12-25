# Adversarial self-audit (depth 2/2, no independent reviewer)

- Claim is only the two explicit witnesses; verified from the
  definition by two separately written stdlib programs (direct
  c=ab/(b-a) enumeration vs divisor enumeration of triples).
- Solver dual bounds are float, uncertified, and explicitly not
  claimed; no exact f(2000)/f(2500) is asserted.
- Novelty search-based only (25 Dec 2026): exact table to N=1781
  (OEIS A390395 b-file / Koch Zenodo 24446808), Dec-2026 submissions
  are asymptotic/conditional. A better explicit witness may exist
  unindexed; these bounds are unconditional regardless.
- Clean-copy run of run.sh performed before publication.
