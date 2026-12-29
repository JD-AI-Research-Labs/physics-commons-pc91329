# A four-degree obstruction for arbitrary local axes

Use six ordered rows of three nonzero real axes $a_{ij}$, with qubit indices $j=0,1,2$. A frame is $w=x+iy$, where $x,y$ are orthonormal. Its normal is $x\times y$. Multiplying a frame by a complex unit changes only the choice of basis at that normal.

We use [Yu's GHZ criterion, Lemma 1](https://github.com/hmyuuu/OP/blob/c397d28c6bdac77a0eb5f92baab84be9122ffd72/problems/pc-091329-3qubit-pure-tomography-6-settings/proof.md). If there are three frames such that
$$
          \Re\prod_j (a_{ij}\cdot w_j)=0\qquad\text{for all }i,        \tag{1}
$$
then the settings admit an ambiguous orthogonal pair. Indeed each $w_j\cdot\sigma$ in its own local basis is $2|0\rangle\langle1|$. The Hermitian part of their tensor product is proportional to the difference of the projectors onto $(|000\rangle\pm|111\rangle)/\sqrt2$ in those bases. Proper-subset data vanish on the difference by a zero trace, and the remaining data vanish by (1).

## The test

Choose different rows $h,k$ and a site $p$. Fix $w_p$ with normal along $a_{hp}$, killing row $h$. In turn, for either remaining site $q$ and either sign $\epsilon$, fix $w_q$ with normal $\epsilon a_{kq}/|a_{kq}|$. This kills row $k$. At the last site $r$ consider the real-linear map $L:\mathbb C^3\to\mathbb R^4$ with rows, in the original order excluding $h,k$,
$$
          (Lw)_i=\Re\big((a_{ip}\cdot w_p)(a_{iq}\cdot w_q)
                                             (a_{ir}\cdot w)\big).
$$
If $L$ vanishes on a frame, (1) holds. Otherwise form the degree
$$
       m(q,\epsilon)=\deg\big[w\longmapsto Lw/|Lw|\big]
       \quad\text{from the frame manifold }SO(3)\text{ to }S^3.
$$
Use the standard [Brouwer degree](https://web.math.ucsb.edu/~bigelow/books/MilnorDiff.pdf) and choose one orientation convention for all four copies. The answer is independent of the two fixed frame phases since their phases can be absorbed in the last frame by a rotation.

**Theorem.** If the six rows have no GHZ ambiguity, all four degrees exist and
$$
                \sum_{q\ne p}\sum_{\epsilon=\pm1}m(q,\epsilon)=0.      \tag{2}
$$
A nonzero sum certifies failure on an open neighborhood, with no symmetry hypothesis on the perturbed axes.

## Proof of the cancellation law

At each of the two remaining sites let $a$ be its unit axis in row $k$. Choose an oriented transverse orthonormal basis $e_1,e_2$ with $e_1\times e_2=a$ and write $e=e_1\cos\theta+e_2\sin\theta$. On the closed cylinder $0\le t\le\pi$, $\theta\in\mathbb R/2\pi\mathbb Z$, take the frame
$$
 z(t,\theta)=\sin t\, a-\cos t\, e-i\,a\times e .
$$
Its normal is $\cos t\,a+\sin t\,e$ and $a\cdot z=\sin t$ is real. At $t=0$ the frame is a constant frame with normal $a$ multiplied by $e^{-i\theta}$. At $t=\pi$ it has normal $-a$ and phase $e^{i\theta}$.

On the product of the two cylinders use these frames, multiplying one by a constant phase so that row $k$ has zero real part. If $a_{kp}\cdot w_p=0$ any phase works. The $h$ row still vanishes. The four remaining real data, normalized to length one, therefore give a smooth map to $S^3$ under the no-ambiguity assumption. Integrate the pullback of a volume form of total mass one over the oriented boundary. The result is zero by Stokes' theorem.

On each face the free angle at the pole sweeps a full frame phase for the *other* cylinder. The interior of that other cylinder parametrizes the entire normal sphere except its poles once, with orientation $dt\wedge d\theta$. Together they parametrize the frame manifold once except for two circles of measure zero. For the product orientation of the cylinders, the signs of the faces at zero and $\pi$ are respectively minus and plus because each preceding full cylinder is even dimensional. The phase signs at those faces are also minus and plus. Moving the phase differential past a full cylinder has positive sign. Thus all four integrals give the four indicated degrees with one common orientation sign. Corners introduce no term. This proves (2). When all boundary maps avoid zero, compactness maintains this under sufficiently small changes of all axes, and homotopy invariance preserves their degrees.

## Computing a degree

In coordinates $(\Re w,\Im w)$ write $Q(w)=(\Re(w\cdot w),\Im(w\cdot w))$, using a bilinear dot product. The zero set of $Q$ on the unit five-sphere is a scaled copy of the frame manifold. For $L$ of rank four orient its kernel plane by the ordered rows of $L$ followed by an oriented kernel basis. Up to one fixed sign, the degree above is the winding of $Q$ around zero on the kernel circle.

To see this, the map $(L,Q):\mathbb R^6\to\mathbb R^6$ has only the origin above zero. Compute its degree on a ball by splitting off the four linear coordinates. This gives the stated winding with the kernel orientation. Equivalently, choose a regular value $\xi\in S^3$ of the normalized frame map and a small $\delta>0$. Preimages of $(\delta\xi,0)$ are exactly the rays over these frame preimages at radii $\delta/|Lw|$, using the scaled unit frames. They lie inside the ball by compactness. The two derivatives of $Q$ transverse to the cone are independent away from zero since $w\cdot w$ has nonzero complex differential. The radial derivative of $L$ is positive in the target radial direction. The remaining three directions have the local degree signs of the normalized frame map. The orientation from the two equations $Q=0$ and the radial direction on the connected frame manifold agrees up to a single global sign with the cylinder convention, independently of $L$. This proves the equivalence.

For a kernel basis $u,v$ let $A=Q(u)$, $B=Q(v)$, $O=A+B$, $D=A-B$ and $E=Q(u+v)-A-B$. Twice the value on $u\cos s+v\sin s$ is
$$
                         O+D\cos 2s+E\sin 2s .
$$
Positive radial rescaling does not affect the winding. If $\Delta=\det(D,E)\ne0$, the ellipse contains zero strictly inside precisely when
$$
                    \Delta^2>\det(O,E)^2+\det(D,O)^2 .
$$
Inside, the winding is twice the sign of $\Delta$ times the orientation sign of the basis. Outside, it is zero. [degree.py](degree.py) records **half** these windings. It skips a test at a singular linear map, degenerate ellipse or equality. It never uses an inconclusive test to infer identification.

## Exact arithmetic

For the fixed axis at site $p$ take perpendicular integer $x\ne0$, put $P=|a_{hp}|^2$, and use $x+i(a_{hp}\times x)/\sqrt P$, omitting a positive normalization. At $q$ use the same convention with squared length $R$ and the chosen sign on the imaginary part. If the two resulting contractions are $a+ib/\sqrt P$ and $c+id/\sqrt R$, the second sign included in $d$, put $w=X+i\sqrt P Y$ at site $r$. After multiplying by $PR$ the real row coefficients on $X,Y$ are respectively
$$
                  acPR-bd\sqrt{PR},\qquad -bcPR-adP\sqrt{PR},
$$
each times the axis at $r$. The coordinate change preserves orientation. Divide the imaginary coordinate of $Q$ by $\sqrt P$ too. Everything now uses integer arithmetic in $a+b\sqrt{PR}$, including signs by squaring when terms oppose.

For zero-based columns $i<j$, let $K_{ij}=(-1)^{i+j+1}$ times the complementary four-column minor, extending by antisymmetry. These are the coordinates of the oriented kernel bivector by cofactor expansion. For any nonzero $K_{ij}$ use columns $K_{\cdot j},-K_{\cdot i}$. Their $ij$ minor is $K_{ij}^2$, giving orientation sign $\operatorname{sign}(K_{ij})$ relative to the bivector. The program also checks the two kernel equations directly.

## Application

Undo the coordinate cycle of [the proposed seven settings](https://github.com/OpenRSI-Foundation/physics-commons/issues/12249) by applying $R^{-j}$ at site $j$, $R(x,y,z)=(z,x,y)$. As in [#13609](https://github.com/OpenRSI-Foundation/physics-commons/issues/13609), the first two seeds become
$$
 ((3,-1,3),(0,-3,1),(-2,-2,-1)),\quad
 ((1,2,0),(-2,3,-3),(-3,-1,-2)).
$$
List each seed followed by its two successive cyclic right shifts. Row six, numbered from zero, is $(-2,1,2)$ on all sites. Delete one row and renumber in order. With the two remaining sites in increasing order and signs plus then minus, the output columns are deletion, $h,k,p$, and the four half-windings.

~~~text
0 2 5 0 [0, 1, -1, -1]
1 3 5 1 [-1, -1, 0, 1]
2 4 5 2 [0, 1, -1, -1]
3 2 5 1 [-1, 1, 0, 1]
4 0 5 2 [0, -1, 1, -1]
5 1 5 0 [0, -1, 1, -1]
6 0 3 0 [0, 1, 0, 0]
~~~

Each sum is nonzero. All seven deletions therefore fail robustly. Deletion six was already proved to fail robustly in #13609. In particular the other six cases do not require a residual cyclic symmetry.

## Extension to more sites

With $n\ge2$ sites and $n+3$ settings, select $n-2$ sites and assign them distinct rows. On each selected site choose the normal along the assigned axis, with either sign. This leaves five rows and two free sites. Each remaining row acquires a fixed complex coefficient from all the selected frames. The cylinder proof applies verbatim using one of these five rows as $k$, including if its coefficient is zero. Thus the same four-degree cancellation is necessary for identification. A failure again gives a GHZ pair since the tensor product of the $n$ frame operators has rank one and zero partial traces. The supplied program treats three sites.

## What a nonzero sum counts

When the four boundary maps avoid zero, the unnormalized four real data on the product of cylinders are a map to $\mathbb R^4$ nonvanishing on the boundary. Their degree at zero is exactly the sum in (2), up to a common sign, by the boundary formula. If the zeros are transverse there are therefore at least $\big|\sum m(q,\epsilon)\big|$ distinct ordered pairs of free normals in the interior. This counts normals, without any assertion about counting distinct state rays under all local symmetries. Each nonzero half-winding sum of absolute value one in the table gives absolute degree two.

### Sharp absolute degree

Each degree has absolute value at most two. If the linear map is not onto then its normalized map misses a point. In rank four even a degenerate ellipse avoiding zero has winding zero. The [six rows in eight.json](eight.json), with $h=0,k=1,p=0$, give half-windings $(-1,-1,-1,-1)$ by the same program, so the upper bound eight for the absolute degree is attained.

There is an open set with at least eight distinct pairs of free normals for this fixed choice of $h,k,p$. To justify the transversality needed for the count, keep the two free sites and the row-$h$ axis at site $p$ fixed initially. At each free site the six axes in this example are pairwise nonparallel. The other five contractions at $p$ are nonzero and can be varied independently over open subsets of the complex plane by varying the axes as nonzero real vectors. Use the same cylinders as before. On their interior, for a row other than $h,k$ the product of the two free contractions can vanish only at a pole of that row at one of the free sites, imposing two real conditions. Partition the interior by which such factors vanish, separating the intersections. A stratum with $j>0$ rows having a zero factor has dimension at most $4-2j$. The other $4-j$ real equations have independent parameter derivatives at a zero, by varying just their respective site-$p$ contractions with the row-$k$ phase held fixed. Since $4-j>4-2j$, the joint zero set on that stratum projects to a set of measure zero in parameter space.

On the remaining stratum all four equations have independent parameter derivatives. Sard's theorem applied to the projection of the smooth joint zero set gives transversality for almost all parameters. The boundary stays free of zeros by compactness, so these regular zeros are finite. The signed count forces at least eight. Invertibility at these zeros preserves them on perturbing **all** axes. This does not claim regularity for the particular integer example itself.
