# Erdős Problem #423 — exact census of the Hofstadter consecutive-sum sequence to 2^29

> **Correction / citation update (2026-12-26).** This is **not an extension** (submission gb7cot): 6anvxn already covered the omitted values below 2^42. Any wording below claiming to extend the frontier is withdrawn. This correction supersedes any contrary novelty, priority, sharpness or wording claim anywhere below in this package. Signed: David Balsa <davidbp87@gmail.com>. Consent to publish: yes. AI disclosure: prepared with Muse Spark 1.3; David Balsa did not personally check this work. No peer review. Finite partial result only — not a complete solution and not prize-eligible.


**Status: PARTIAL (finite census). The problem remains open. This is not a
complete solution and claims no prize** (no Erdős prize is listed for #423 on
erdosproblems.com / the erdosproblemaday board, checked 2026-12-25).

## Problem

Let a₁=1, a₂=2, and for k≥3 let a_k be the least integer > a_{k−1} which is
the sum of at least two consecutive terms of the sequence (Hofstadter; OEIS
A005243). What is the asymptotic behaviour of this sequence? It is conjectured
that a_n = n + o(n). Known: a_n − n is nondecreasing and unbounded (Bolan,
Tang 2026, arXiv:2603.09939), a_n ≥ n + (log log n)/log 20 − O(1), and
a_n ≪ n^{688/413+o(1)} (Tang, via Cushman). The asymptotic remains open.

## Result (exact, finite)

Let H(X) = #{holes ≤ X}, a hole being a positive integer not in the sequence.
We computed the exact term/hole census through X = 2^29 = 536,870,912,
extending the previous exact frontier 2^25 (erdosproblemaday working report,
2026-07-28) by a factor of 16:

| X | H(X) | terms ≤ X |
|---|---:|---:|
| 2^25 = 33,554,432 | 4,302 | 33,550,130 |
| 2^26 = 67,108,864 | 5,595 | 67,103,269 |
| 2^27 = 134,217,728 | 7,423 | 134,210,305 |
| 2^28 = 268,435,456 | 9,965 | 268,425,491 |
| 2^29 = 536,870,912 | 13,260 | 536,857,652 |

(Full table 2^10..2^29 in `table_2e29.csv`; complete hole list in
`holes_2e29.csv`, SHA-256 of the comma-joined list
`a635b94a4c3d280523f7847a364bbb1325659fbd880ddf29efdae3ae2d76ce02`.)

Further exact finite facts through 2^29:

- a_{536857652} = 536,870,912, so a_n − n = 13,260 at n = 536,857,652.
- Every run of ≥2 consecutive holes is one of the 11 runs already known
  through 2^25, the last being (394,395): **every hole from 396 through 2^29
  is isolated**.
- 144 odd holes, the last being 506,550,271 (odd holes have not stopped).
- The only power-of-two holes are still 4, 64, 128, 4096.
- Largest spacing between consecutive holes: 1,225,472, between 427,046,912
  and 428,272,384.
- H(2^29)/2^29 ≈ 2.47×10⁻⁵, consistent with (not evidence for) H(X)=o(X).

## Novelty check (2026-12-25, before computing)

- erdosproblems.com/423: open; Tang/Cushman bounds as above; no census past
  the OEIS data.
- OEIS A005243 b-file: n ≤ 1000 (last update 2025-09-10); complement A048973.
  A118166 implies terms were known to ≈1.67×10⁶ by 2011.
- erdosproblemaday report/423 (2026-07-28): exact through 2^25, H=4,302,
  hole-list SHA-256 `37b6b4d4…2264`, all hole runs classified. We reproduce
  this frontier exactly (see Verification) and reproduce it (not an extension; see correction above).
- Zenodo/DataCite and Dec-2026 claim searches by problem number: no census
  beyond 2^25 and no resolution of the asymptotic found (Dec-2026 Lean work
  formalises the known Bolan–Tang infinite-complement variant only).

## Method

A = {1,2} ∪ {sums of blocks of ≥2 consecutive terms}. Scanning v=2..X, when
v is a term we mark every block sum ending at v (v + a_{j−1},
v + a_{j−1} + a_{j−2}, …) up to X; all marks exceed v, so the bit table is
exact by induction. Previous terms are recovered by scanning set bits of the
term bitset downward, so memory is X/8 bytes (67 MB at 2^29).
`census423.c`, 5.07×10⁹ marks, 72 s single-core (nice -n 10).

Reproduce:
```
gcc -O3 -march=native -o census423 census423.c
nice -n 10 ./census423 29 holes_2e29.csv table_2e29.csv
```

## Verification (adversarial self-audit)

`verify423.py --negative` (independent implementations):
1. Literal greedy definition (block-sum set, terms generated in index order)
   to value 4000; matches OEIS prefix 1,2,3,5,6,8,10,11,14,16,17,18,19,21,
   22,24,25,29,30,32 and the sieve membership bits.
2. Terms-list bytearray sieve (the July report's algorithm) to 2^22; hole
   list identical to the census prefix.
3. July 2026 frontier reproduced exactly: H(2^10..2^25) table and hole-list
   SHA-256 `37b6b4d4…2264`; runs, 108 odd holes, max spacing 206,016,
   power-of-two holes 4,64,128,4096 all match.
4. Negative controls: extra/dropped/shifted hole in the data file are all
   rejected by the verifier.

Clean-copy test: rebuilt and re-ran from a fresh directory (see batch record).

## Caveats

Finite census only. It does not prove a_n = n + o(n), any linear bound, or
that hole runs / odd holes / power-of-two holes behave as observed beyond
2^29. Not peer reviewed.

## Disclosure

Prepared with AI assistance (Muse (Meta) Spark 1.3) at the direction of
David Balsa <davidbp87@gmail.com>, who authorised the work but did not
personally check the mathematics. Consent to publish: yes.
