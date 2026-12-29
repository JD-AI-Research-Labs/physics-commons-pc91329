# Reduction of the six-setting problem to the GHZ obstruction

Work in the real setting space $S=((\mathbb {RP}^2)^3)^6$, of dimension
36. Consider rank-two witnesses normalized to have eigenvalues $1,-1$.

**Claim.** Outside a semialgebraic subset of $S$ of dimension at most 35,
every witness is of GHZ type, namely a phase times
$|u_1u_2u_3\rangle\langle u_1^\perp u_2^\perp u_3^\perp|$ plus its adjoint.
Consequently six settings identifying all pure states exist if and only
if some six settings avoid all GHZ witnesses. In particular a universal
negative answer is equivalent to a universal GHZ obstruction.
The claim about individual witnesses is generic only.

The proof uses the elementary dimension rules for real semialgebraic
sets, including the bound by base dimension plus maximum fiber dimension
(see [semialgebraic triviality, Theorem 4.1](https://users.fmf.uni-lj.si/cimpric/courses04/seminar/SAG.pdf#page=63)).
All the incidence conditions below are polynomial in real coordinates,
or projections of such conditions. A proper polynomial zero set in an
affine chart has codimension at least one.

## Preliminary exclusions

Assume on each site that every three axes are independent. The
exceptional sets have dimension at most 35. Every one-site Pauli
coefficient of a witness $Q$ is then zero. Let $T_{ij}$ be its real
$3\times3$ matrix of two-site Pauli coefficients and let $F$ denote
the trilinear form of its three-site coefficients. Use traces, with
identity on the unused sites. For axes $(A,B,C)$ the four remaining
data are
$$
 A^T T_{12}B,\quad A^T T_{13}C,\quad B^T T_{23}C,\quad F(A,B,C).
$$

A nonzero matrix of rank one cannot occur, since each factor can
annihilate at most two of six local axes. We may also exclude nonzero
rank-two matrices having equal nonzero singular values. Up to scale
each such matrix is specified by its two kernel lines and an isometry
between their orthogonal planes, in dimension $2+2+1=5$. Its bilinear
equation cuts each row to dimension at most 5. The union over these
matrices of the possible six rows has dimension at most $5+6\cdot5=35$.
Apply this to each pair of sites. Call such a matrix conformal below.

The space of normalized $Q$ with zero single-site terms has dimension
at most 17. Indeed the orbit of $Q$ has dimension $64-36-1-1=26$.
Where the nine local constraints have independent differentials, their
common zero set has dimension 17. Otherwise some nonzero traceless
local sum $H=H_1+H_2+H_3$ (with identities on the other sites) has
$\operatorname{Tr}(H[X,Q])=0$ for every skew-Hermitian $X$, hence
$[H,Q]=0$. The two eigenlines of $Q$ with eigenvalues $1,-1$ then
belong to a common eigenspace of $H$, because
$\operatorname{Tr}(HQ)=0$. In a product eigenbasis of the three local
terms each eigenspace has dimension at most four, since flipping a bit
at any nonzero term changes the eigenvalue. The three local bases cost
at most six real parameters as lines, and the subset of basis strings
in the eigenspace has finitely many choices. The two ordered orthogonal
lines within dimension four cost at most $6+4=10$ more. This bounds
the exceptional part by 16.

## If a pair term vanishes

Write $Q=|u\rangle\langle u|-|v\rangle\langle v|$ for orthonormal
states. Assume $T_{23}=0$. Equality of the reduced states on 23 gives
$v=(U_1\otimes I)u$ for a one-qubit unitary by the Schmidt decomposition.
Orthogonality makes its two eigenvalues opposite and their weights
equal. Equality of the reduced states on qubit 1 then gives, in its
eigenbasis and up to an irrelevant phase,
$$
 u=(|0\rangle a+|1\rangle b)/\sqrt2,\qquad
 v=(|0\rangle a-|1\rangle b)/\sqrt2,
$$
where $a,b$ are orthonormal in $\mathbb C^4$. Thus $Q$ costs at
most $2+12-1=13$ parameters, from the first basis axis and the
orthonormal pair modulo common phase.

If also $T_{13}=0$, the same argument gives a sign unitary on
qubit 2 producing $v$ from $u$. Its sign can be chosen to match the
first one exactly, since the two commuting Hermitian involutions have
joint eigenvalues $\pm1$ and both send $u$ to the same ray.
Thus $u=(|00\rangle c+|11\rangle d)/\sqrt2$ and $v$ has the opposite
relative sign. The $12$ term is either zero when $\langle d,c\rangle=0$,
giving a GHZ witness, or conformal. Indeed in the transverse planes
its form is a constant times
$\Re[\langle d,c\rangle (A_x+iA_y)(B_x+iB_y)]$.

Now suppose both $T_{12}$ and $T_{13}$ are nonzero. Put
$p(A)=T_{12}^TA$, $q(A)=T_{13}^TA$. They both have kernel the
first $Z$ axis, since the displayed $Q$ is off-diagonal on site 1
and ranks one are excluded. For any other $A$ the equations require
$B\perp p(A)$ and $C\perp q(A)$. The triple term on these two planes
cannot vanish identically for generic $A$. Here is a proof.

If it did, the polynomial identity
$$
 F(A,p(A)\times Y,q(A)\times Z)=0
$$
would extend to all complex arguments. Take $A=(1,i,0)$ and contract
$Q$ with $A\cdot\sigma$ on qubit 1, giving $2|b\rangle\langle a|$.
Its matrix of Pauli coefficients, now including identity, is
$$
 \begin{pmatrix}0&q(A)^T\\ p(A)&F(A,\cdot,\cdot)\end{pmatrix}.
$$
Both $p(A)$ and $q(A)$ are nonzero. The lower right block vanishes
on their respective orthogonal planes, with bilinear pairing, since
cross product by a nonzero complex vector maps onto its orthogonal
plane. Thus that block has form $p(A)r^T+s q(A)^T$, giving the full
matrix rank at most two. But the coefficient rank of
$|b\rangle\langle a|$ in any product operator basis is the product
of the Schmidt ranks of $a,b$. In matrix units this follows by
reshuffling into the Kronecker product of their two amplitude
matrices, one conjugated. Therefore at least one of $a,b$ is a
product vector. The partial trace of $|b\rangle\langle a|$ onto
qubit 2 then has rank at most one. It is traceless and nonzero,
so its Pauli vector $p(A)$ is isotropic. Its real and imaginary
parts are orthogonal with equal lengths, making $T_{12}$ conformal,
a contradiction.

Consequently except for a proper algebraic set of $A$ the triple
equation cuts down the product of two projective lines by at least
one dimension. Such rows have dimension at most $2+1=3$. For the
exceptional $A$ away from the kernel the bound is $1+2=3$. At the
kernel the row can have dimension 4, but at most one row can be
there by general position. The incidence over these $Q$ therefore
has dimension at most $13+4+5\cdot3=32$.

## Three nonzero pair terms

Use the same notation $p,q$ and put $W=T_{23}$. If $A$ is in the
kernel of either map, its choice is isolated and $B^TWC=0$ alone
leaves at most three dimensions. Otherwise $B,C$ belong to the
two projective lines above. Unless **both** $B^TWC$ and $F(A,B,C)$
vanish identically on these lines for generic $A$, the row space
again has dimension at most three. This uses the same polynomial
cross-product test as before. We rule out that exceptional identity.

For generic $A$, vanishing of the bilinear form on the two planes
means $W=p(A)r^T+s q(A)^T$ for some $r,s$. Since its rank is at
least two, it has rank two and its column and row planes contain
$p(A)$ and $q(A)$ respectively. As $A$ varies they must equal
the images of $p,q$. In those two planes let $J_2,J_3$ be quarter
turns. Then $(J_2p(A))^T W J_3q(A)=0$. This is a nondegenerate
pairing of planar vectors, hence $q(A)$ is proportional to $L p(A)$
for one fixed invertible planar map $L$. Two surjective linear maps
with pointwise proportional images are constant multiples, as is
seen by testing preimages of two independent vectors, their sum,
and their translates by kernel vectors. Thus $p,q$ have a common
kernel. Altogether each qubit has a common kernel axis $n_i$ for
the two incident matrices.

For generic $A$ put $C=n_3$. Vanishing of $F$ on the two planes
shows $F(A,\cdot,n_3)$ proportional to $p(A)$, hence by the same
linear argument
$$
                   F(A,B,n_3)=c\,A^T T_{12}B
$$
for one real scalar $c$ and all $A,B$. The identical conclusion
holds for $F(A,n_2,C)$ and $T_{13}$. Also $F(n_1,n_2,C)=0$
and $F(n_1,B,n_3)=0$. Finally $F(A,n_2,n_3)=0$ directly.

Take the $n_i$ as local $Z$ axes. Every diagonal entry and every
matrix entry between strings differing by one bit vanishes, by
the Pauli expansion. Hence $u$ and $v$ have the same coordinate
moduli, and on adjacent occupied vertices of the binary cube
their relative phase is the same. In each square with fixed
third bit at most one of the two opposite vertex pairs has a
nonzero entry of $Q$, since otherwise all four are occupied and
joined by edges. The proportionality of $F(A,B,n_3)$ to
$A^T T_{12}B$ says the two diagonal blocks of $Q$ at third bit
zero and one, viewed as operators on 12, are proportional to
one fixed operator. Indeed their sum and difference have only
transverse two-site coefficients and the latter is $c$ times
the former.

If both blocks were nonzero they would have the same active
opposite pair. Then the four occupied vertices are two vertical
edges with opposite endpoints in each square. Any additional
occupied vertex joins these edges, impossible since the active
entry requires different phases. On these four vertices alone
there is no nonzero $13$ or $23$ term, again impossible.
Thus precisely one block contributes, and it has one active
opposite pair. This makes $T_{12}$ conformal, as in the two-zero
case, possibly with conjugation of one transverse coordinate.
This contradiction proves the row bound.

The incidence has dimension at most $17+6\cdot3=35$. All
non-GHZ exceptions together are thus contained in a semialgebraic
set of dimension at most 35. Finally the GHZ witness family is
compact, so avoiding it is open. An open set of settings avoiding
GHZ would contain a point outside the exceptional set and such
a point identifies every pure state. The reverse implication
is immediate. This proves the claimed existential equivalence.
