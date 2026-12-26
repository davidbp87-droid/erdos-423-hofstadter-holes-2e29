Subject: Erdős Problem #423 — PARTIAL — exact Hofstadter-sequence census to 2^29

> **Correction / citation update (2026-12-26).** This is **not an extension** (submission gb7cot): 6anvxn already covered the omitted values below 2^42. Any wording below claiming to extend the frontier is withdrawn. This correction supersedes any contrary novelty, priority, sharpness or wording claim anywhere below in this package. Signed: David Balsa <davidbp87@gmail.com>. Consent to publish: yes. AI disclosure: prepared with Muse Spark 1.3; David Balsa did not personally check this work. No peer review. Finite partial result only — not a complete solution and not prize-eligible.


Dear Erdős Problem a Day team,

I submit a finite partial result on Erdős Problem #423. The problem
remains open; this is not a complete solution and claims no prize.

Result: exact term/hole census of the Hofstadter consecutive-sum
sequence (A005243) through X = 2^29 = 536,870,912, extending the
July 2026 working report's exact frontier 2^25 by a factor of 16
(whose H-table and hole-list hash we reproduce exactly).
H(2^26)=5,595, H(2^27)=7,423, H(2^28)=9,965, H(2^29)=13,260;
a_{536857652}=536,870,912. Every hole from 396 through 2^29 is
isolated (no new run of >=2 consecutive holes); 144 odd holes, last
506,550,271; power-of-two holes still only 4, 64, 128, 4096; largest
hole spacing 1,225,472. Complete hole list included, SHA-256
a635b94a4c3d280523f7847a364bbb1325659fbd880ddf29efdae3ae2d76ce02.

Package (code, data, logs, verification): https://github.com/davidbp87-droid/erdos-423-hofstadter-holes-2e29

Method and verification are documented in the package README,
including two independent implementations (literal greedy definition;
terms-list sieve) and negative controls. Caveats: finite census only;
it does not prove a_n = n + o(n) or any asymptotic statement.

Outcome class: PARTIAL (finite census).
Consent to publish this submission and the package: yes.

Disclosure: this work was prepared with AI assistance (Muse (Meta)
Spark 1.3) at my direction. I authorised the work and this submission
but did not personally check the mathematics. It has not been peer
reviewed.

David Balsa <davidbp87@gmail.com>

