# Research record

## 30 December 2026

The [catalogue](https://erdosproblemaday.com/problem/616) and [formal statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/616.lean) ask for the extremal transversal number of local uniform hypergraphs. See the [community catalogue](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml) for status.

The classical one-core construction gives the threshold studied here. For background see [the working report](https://erdosproblemaday.com/report/616), [Osorio Oviedo](https://github.com/osvo/erdos-616-adaptive-exclusions/blob/790892853f6f9a91509de9512ac6f86b430af9a3/improve616.tex), and [the subsequent two-support draft](https://github.com/elcontemplador/erdos-616-two-supports/blob/4bf37b0969c364eca7a314bd4b02ae064a8c8ba2/PROOF.md). The last draft proposes the general inequality $1600r>8001t$ when $\tau>t$. The present paper does not verify its proof or improve its unrestricted bound.

### Starting point

[Seijo's Section 2](https://github.com/palmentropyc/erdos-616/blob/0247f2d866548203c6d65310c6eb5cccfad2b7d4/PROOF.md) identifies an open case where all simultaneous placements occur. We use its avoidance principle and repeated-profile comparisons. Tracking only the minimum mass gave insufficient control of profiles with nearly full blocks.

### Development

* The new potential charges a loss from large shares to changes in the next profile. Minimizing it yields $3r\ge16t-8(h-1)$.
* The first integer argument required both quotas and their complements to exceed a large multiple of $h$. This ruled out small blocks. Also, a broad stability claim would fail for a core with optional extra blocks of negligible relative size. The paper only derives the required estimates under a hypothetical violation.
* To accommodate small blocks, track a weighted support through consecutive steps, retain large balanced blocks, and keep an explicit budget for discarded mass. An auxiliary avoidance choice bounds the next outside mass. Rounding all but one capacity to a multiple of three permits a strict descent in an integer error.
* A separate discrete potential works around a cycle whenever every positive retained entry is at least 60. The bound is independent of the number of blocks.
* Independent AI review identified a missing endpoint in a preliminary sum in the support argument. The revised proof sums nine transitions and keeps the positive term $2d$ throughout. This controls the mass at index 8 used in the next estimate.

### Reproduction and limits

Run the [program](checks.py) with assertions enabled and compare its output with [results.txt](results.txt). The negative controls include removing the rounding term, removing the charge for lost blocks and dropping the high-share correction. The tests sample the rounding construction and exhaust the indicated finite grids. Mathematical validity rests on the written inequalities.

The open step is to force enough excess in four edges without assuming that arbitrary simultaneous placements are available. Even a partition into singletons is permitted, but then both routes to the exact inequality can fail their hypotheses. A natural next test is to replace the placement assumption by explicit lower bounds for the overlap supplied by different edges avoiding the same prescribed points.
