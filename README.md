# Local transversals and Erdős problem 616

**Two partial results for [problem 616](https://erdosproblemaday.com/problem/616).** The exact answer for arbitrary families remains open.

* [General bound](general/README.md) · [PDF in Spanish](general/general.pdf) · [Source](general/general.tex) · [Checks](general/check_616.py)
* [Sharp bound for complete block patterns](profiles.pdf) · [Source](profiles.tex) · [Checks](checks.py)
* [Explicación en español](Explicacion.md) · [Research record](RESEARCH.md)

## The question

Let $r\ge 3$. Call an $r$-uniform hypergraph local if every nonempty subfamily whose union has at most $3r-3$ vertices has a common vertex. How large can its transversal number $\tau$ be? The one-core construction gives $1+\lfloor 3r/16\rfloor$. The sharp upper bound in general is unknown.

## Arbitrary local families

The [general paper](general/README.md) proves

$
1+\lfloor 3r/16\rfloor\le T(r)\le\left\lceil\frac{1300r}{6501}\right\rceil,
$

where $T(r)$ denotes the largest possible $\tau$. The lower bound is classical. Our contribution is the upper bound. In particular $T(13002)\le2600$, compared with $2601$ from the [two-support draft of 29 December](https://github.com/elcontemplador/erdos-616-two-supports/blob/4bf37b0969c364eca7a314bd4b02ae064a8c8ba2/PROOF.md). See the [proof guide and reproduction instructions](general/README.md).

## Complete block patterns

The [block paper](profiles.pdf) answers the question left open in [Section 2 of Seijo's note](https://github.com/palmentropyc/erdos-616/blob/0247f2d866548203c6d65310c6eb5cccfad2b7d4/PROOF.md).

Let $\tau>t\ge1$ for an integer $t$. Fix disjoint finite blocks of sizes $n_i$. A profile records the number $k_i$ of points an edge takes in each block. For every occurring profile **every simultaneous placement** of these quotas must occur. Each point outside the blocks must be private to at most one edge.

Write $a_i$ for the largest quota ever taken in block $i$. A quota is relevant if $k_i+a_i>n_i$. Let $h$ be the maximum number of relevant quotas in one profile.

* Always $3r\ge 16t-8(h-1)$.
* The sharp integer bound $3r\ge 16t$ holds if $t\ge10^9h$.
* It also holds, without the preceding size restriction, if every relevant quota is at least $60$.

In particular, for any sequence with $h=o(t)$ the exact bound holds eventually. Individual blocks can be small, patterns may vary with $t$, and a quota can fill its block. In Seijo's fixed-block setting this gives the lower bound $16/3$ on the limiting ratio $r/t$ for all share patterns. His Theorem B gave $117/23$ in general and $16/3$ under an additional mass hypothesis. The single-core example shows that the new integer threshold is attained.

Singleton blocks encode completely general finite families. If every vertex receives its own block, $h=r$ and neither sufficient condition holds.

## How to check the block paper

The proof is analytic and combinatorial. No computational assumption enters it. Section 2 gives the finite placement and avoidance inequalities. Section 3 controls changes in the distribution of shares along an avoidance sequence. Section 4 uses a strict descent in an integer error to recover the exact threshold, with an explicit charge for blocks lost at each stage. Section 5 gives an independent discrete argument for quotas bounded below.

Run the following commands at the repository root with Python 3.10+ and Tectonic.

```sh
python -I -S -B checks.py
tectonic -X compile profiles.tex
```

The program uses only the Python standard library. See [the recorded output](results.txt). It enumerates the arc construction, tests the potential inequalities by exact integer arithmetic, checks how rounding affects the descent, and enumerates all quadruples in the one-core examples for $t=1,2,3$. It also checks deliberately weakened inequalities that fail. These finite tests are diagnostics. They do not prove the unbounded statements.

## Authorship and review

Research directed by Lidia López Sanz. OpenAI Codex (GPT-6) developed the mathematical arguments, wrote the papers and code, and performed computational checks. Separate AI agents reviewed the arguments adversarially. No human peer review, proof-assistant verification or certified priority is claimed. Each paper links the sources on which it builds.
