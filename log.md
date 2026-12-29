# PC-91329 · Research record, 29 December 2026

## 16:29–16:32 · Prior work and choice

The problem asks for the cost of covering **every** pure state. Six settings remain between the known failure of five and a successful seven. We chose this gap because an obstruction for whole classes can directly narrow the design space. The catalogue and live search identified the [problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/12249), [Yu's five-setting proof](https://github.com/hmyuuu/OP/blob/c397d28c6bdac77a0eb5f92baab84be9122ffd72/problems/pc-091329-3qubit-pure-tomography-6-settings/proof.md) and [Titov's cyclic result](https://github.com/DTitovAI/physics-commons-research/blob/d1a58f18dbb5afe2ec517d5e8e03559c9891bd61/pc-91329/proof.md). The first proof leaves four equations after killing two rows of six. Its simultaneous-definiteness argument for three variables need not apply to a real two-plane.

## 16:32–16:37 · From the failed definiteness test to degrees

On the kernel plane the real and imaginary parts of the null quadratic trace an ellipse. Its winding is the relevant invariant. Initial numerical tests using singular value decomposition suggested noncancellation for many row pairs, with both signs present. Using the full sphere of each free normal and retaining the missing phase circles at the poles leads to four boundary degrees. Independent work with a quotient bundle gave a second route to the same winding test.

We implemented the integer and quadratic-radical calculation. On 500 exploratory integer arrays the test always found a certificate. No inference about untested arrays follows. For all seven deletions of the proposal example the exact half-winding sums have magnitude one. Independent sampled phase windings from orthogonal kernel bases agreed on all 28 entries. The extension to an absolute degree of eight uses a separate integer example. Orientation conventions in the two programs used in development differ by a common sign.

## 16:34–16:40 · Independent routes

For non-GHZ witnesses a parameter count alone fails when the pair equations become dependent. Examining vanishing pair terms separately and excluding the conformal pair matrices in generic positions resolves the exceptional dimension count. The three-pair case uses the support graph of the two states in product coordinates. The result is a reduction of the existence question.

A second approach counted zeros in the presence of order-three symmetries. The Euler number at a slice with four fixed points is zero but a single fixed point must contribute modulo three. We examined six equiangular axes as a test case. Direct projections gave many singular ellipses, so the numerical winding test alone was inadequate there. The six sign patterns up to complementation instead force a common order-three symmetry. Independent enumeration produced 12 cycles, 6 unordered patterns and 720 distinct actions. The proof in [axes.md](axes.md) requires no enumeration.

## 16:40–16:42 · Verification and limits

We checked the [original verifier](https://github.com/hmyuuu/OP/blob/5c5cc52559f86df810cd2b54df54a443d20518d7/proposals/op-0069-three-qubit-pure-state-six-local-settings/verify_proposal.py) from the pinned proposal, including its default controls and the separate witness in fixed.json. We rechecked the distinction between an ambiguous example and a universal impossibility proof. We also checked orientation signs on all four faces, repeated-axis cases, the semialgebraic dimension bounds and the mixed symmetry example. A general proof would still have to treat arrays where the signed degrees cancel or provide a certified GHZ-free array. A zero signed count does not imply absence of witnesses.

Background consulted includes [Carmeli et al.](https://arxiv.org/abs/1504.01590), [Ma et al.](https://arxiv.org/abs/1601.05379) and [Li et al.](https://arxiv.org/abs/2610.12320). For standard mathematical tools see [semialgebraic triviality](https://users.fmf.uni-lj.si/cimpric/courses04/seminar/SAG.pdf#page=63), [Brouwer degree](https://web.math.ucsb.edu/~bigelow/books/MilnorDiff.pdf) and [Euler numbers](https://people.math.wisc.edu/~jwrobbin/951dir/divisors.pdf#page=3). The [selected events](trace/steps.json) are technical excerpts, including diagnostics. The exact proofs and reproduction instructions are in the linked materials.
