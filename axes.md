# Locally best-spread axes still fail

At a single site let $v_1,\ldots,v_6$ be unit representatives of the six axis lines. Maximize the smallest acute angle between any two of the lines. This is equivalent to minimizing $\max_{i\ne j}|v_i\cdot v_j|$.

**Theorem.** If the six axes solve this local optimization at each of the three sites, the six settings fail pure-state identification for **every** matching of the axes across the sites.

Indeed $\sum_{i,j}(v_i\cdot v_j)^2=\operatorname{tr}\big((\sum_i v_i v_i^T)^2\big)\ge6^2/3=12$, by the eigenvalue mean square inequality applied to the frame operator. Thus the maximum absolute inner product is at least $1/\sqrt5$. Equality is attainable with the normalized cyclic shifts of $(0,1,\pm(1+\sqrt5)/2)$, as follows by direct multiplication. Equality forces all off-diagonal absolute inner products to be $1/\sqrt5$ and $\sum v_i v_i^T=2I$.

For each labeled triple of rows color it by the sign of
$$
               (v_i\cdot v_j)(v_j\cdot v_k)(v_k\cdot v_i).
$$
This coloring is independent of representatives. At each site, change the signs so that the five other representatives have positive inner product with the first. On those five vertices draw the edges for positive inner products. Each vertex has degree two. Indeed for $i\ne1$,
$$
 0=v_i^T(2I-v_1v_1^T-v_i v_i^T)v_1
   =\sum_{j\ne1,i}(v_i\cdot v_j)(v_j\cdot v_1),
$$
so there are two signs of each kind. The graph is therefore a 5-cycle, determined exactly by the colors of the triples through vertex one. These colors determine all remaining colors by the normalized Gram matrix. All 12 labeled 5-cycles occur by permuting the five labels. Complementing the cycle flips every triple color, since every triple not using vertex one changes all three signs. Thus, ignoring a global color swap, there are six patterns.

The permutations of six rows act on the six patterns as the full symmetric group. Here is a direct faithfulness check. A transposition of two labels among the five moves some pattern, as does a 3-cycle. In fact no 3-cycle fixes an unordered pair of complementary cycles on those five vertices. It would have to preserve each cycle, whose automorphism group has order ten. The kernel is normal. If it contains a nonidentity permutation $\pi$, take a transposition $\tau$ with $\pi\tau\pi^{-1}\ne\tau$ (some two-element subset moves). The commutator is either a 3-cycle or a double transposition. In the latter case repeat with that double transposition and a transposition joining a moved point to a fixed point, obtaining a 3-cycle. This is impossible by conjugacy of 3-cycles. Injection now gives surjection by the equal group sizes.

Consequently there is a row permutation of exact order three preserving all three site patterns. In the action on the six patterns one simply cycles three unused patterns. It preserves the colors themselves at each site since an element of order three cannot interchange two colors. The normalized Gram matrices before and after the row permutation are therefore identical. Hence at each site the row permutation is implemented on the lines by an orthogonal transformation, which may be negated to make it a rotation. Its cube fixes all lines, hence is the identity. Indeed pairwise nonorthogonality forces the six signs of a line-fixing rotation to agree, the lines span, and the negative identity is improper. These rotations are nontrivial because the lines are distinct. The [local order-three obstruction](rotations.md) now proves the theorem.

## Further restrictions on local symmetries

Any nonidentity local rotation symmetry of order five, acting without a site permutation, also forces failure. By [Yu's repeated-axis theorem](https://github.com/OpenRSI-Foundation/physics-commons/issues/13426) we may assume no local line repeats. If all rows are fixed a nontrivial site uses only the polar axis, impossible. Otherwise there is a five-cycle and a fixed row. All three rotations are nonidentity, with fixed row polar at every site. Choose the poles so their angles are $2\pi/5$ or $4\pi/5$. Two sites have equal angles. Align the initial azimuths there, so all five paired axes have equal azimuths in their own coordinates.

On these two sites use $X\otimes Y-Y\otimes X$, with Pauli matrices in these coordinates. It has only the two nonzero off-diagonal entries between $01$ and $10$, is traceless Hermitian of rank two and gives zero data on the pair, since every measured transverse determinant vanishes. Tensor with any pure projector on the third site. The resulting matrix is still of rank two and gives zero on every measured product. This proves failure.

In particular, if a finite local rotation symmetry has order divisible by three or five, a power of it already rules out identification. Here order refers to the order in the direct product of the three rotation groups.
