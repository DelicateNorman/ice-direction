# How accurately must ice-flow direction be measured?

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)  
Equal proposers. New question and partial results for review.

## 1. Thickness uncertainty at a sliding transition

Two glaciers with different beds and different basal slip can have nearly the same surface elevation and speed. Knowing the direction of motion can help by constraining the lateral redistribution of flux. We ask how large the worst hidden difference in ice thickness can be when these three surface observations have finite precision.

Our setting is an idealized two-dimensional horizontal strip of steady shallow ice. The inflow flux is fixed. We work away from divides and margins and keep the rheology fixed. A difficulty remains even there: the flux at fixed speed and slope is stationary with respect to thickness at the physical no-slip endpoint. In a transverse pattern there is a second effect: one derivative of an elevation perturbation changes the flow direction; another, integrated along flow, changes the distribution of flux.

We give two-sided **order** estimates for review. If both elevation and speed have tolerance $\epsilon$, the direction starts to matter at tolerance of order $\epsilon^{3/4}$. Improving direction to accuracy $\epsilon$ changes the worst thickness error from order $\epsilon^{1/4}$ to order $\epsilon^{1/3}$. The new problem asks for the sharp function in the transition between the regimes.

These estimates concern deterministic differences between admissible models. They are not empirical error estimates for a given glacier or a proposed prior on the basal fields.

\newpage

## 2. Dimensionless model

Let $\Omega=[0,1]\times(\mathbb R/\mathbb Z)$, with coordinates $x$ downstream and $y$ transverse. Let $S,H,B$ be smooth real fields up to the boundary: surface elevation, ice thickness and scaled basal sliding coefficient. Bed elevation is $S-H$. Define
$$
 \begin{aligned}
 P&=-\nabla S,\quad p=P_x,\quad t=|P|,\quad n=P/t,\\
 V&=t^3 H^3(H+B),\\
 Q&=n\,t^3 H^4(4H/5+B).
 \end{aligned}                                                       \tag{1}
$$
A subscript $x$ or $y$ on a vector denotes a component. The surface velocity is $Vn$. Here $Q$ is depth-integrated ice flux. These formulas are the cubic Glen shallow-ice laws with a sliding term proportional to the cube of the basal shear magnitude. See [1, Eqs. (7), (10)–(13)]: choose velocity units to remove the common deformation coefficient and absorb twice the sliding-to-deformation coefficient ratio into $B$ in thickness units. Integrating the deformational velocity profile proportional to $H^4-(S-z)^4$ over depth gives $4H^5/5$; the sliding velocity contributes its full value times $H$.

Impose
$$
 \begin{gathered}
  1/2\le H\le2,\quad 0\le B\le1,\quad 1/2\le p,\quad t\le2,\\
  |\nabla H|\le1,\qquad |\nabla B|\le1,\qquad
           \|\nabla^2 S\|_{\rm op}\le1,\\
  \nabla\cdot Q=0,\qquad Q_x(0,y)=4/5 .
 \end{gathered}                                                       \tag{2}
$$
Use Euclidean lengths. There is no other boundary data, no accumulation within the strip and no longitudinal stress term. The class contains $S=-x,H=1,B=0$. The normalization is in horizontal and vertical scales specific to the shallow model; $p=1$ need not be a physical slope of one.

\newpage

## 3. Sharp crossover question

Consider two triples satisfying (1)–(2), with labels 1 and 2. Write $\delta$ for first minus second. For $\epsilon>0,\ 0\le\eta\le2$, let
$$
 W(\epsilon,\eta)=\sup\|\delta H\|_\infty,\quad
  \|\delta S\|_\infty\le\epsilon,\quad
  \|\delta V\|_\infty\le\epsilon,\quad
  \|\delta n\|_\infty\le\eta .                                      \tag{3}
$$
The three inequalities constrain the pairs in the supremum. Norms are pointwise suprema on the closed strip. In particular $\eta=2$ makes no demand on direction; the direction error is chordal distance, not an error in an angle coordinate. No derivatives of noisy data are supplied. These are **pairwise** tolerances, not error radii about a prescribed observation.

**For every fixed $\kappa>0$, determine**
$$
 \begin{aligned}
 C_-(\kappa)&=\liminf_{\epsilon\downarrow0}
    \epsilon^{-1/4} W(\epsilon,\kappa\epsilon^{3/4}),\\
 C_+(\kappa)&=\limsup_{\epsilon\downarrow0}
    \epsilon^{-1/4} W(\epsilon,\kappa\epsilon^{3/4}).
 \end{aligned}
$$
**Do the two functions agree?** A variational characterization independent of the vanishing noise parameter, with a proved method of arbitrarily close upper and lower enclosure at positive rational $\kappa$, would count. The separate order bounds below do not determine these functions.

The precision of the question matters for an observing strategy: a factor of two in thickness uncertainty corresponds to a factor of sixteen in the elevation tolerance in a fourth-root regime. The same limiting quantities describe bed elevation since the difference between the two error norms for any given pair is at most $\epsilon$.

\newpage

## 4. What we can prove

**Theorem (for review).** Uniformly in $0\le\eta\le2$ for sufficiently small $\epsilon>0$,
$$
 W(\epsilon,\eta)\asymp
             \min\{\epsilon^{1/4},(\epsilon+\eta)^{1/3}\}.            \tag{4}
$$
Here $\asymp$ means upper and lower bounds by positive absolute multiples. In particular
$$
 \begin{aligned}
 0<&\ (\sqrt{0.3}-\sqrt{0.1})
       \min\{2^{1/4},(2\kappa)^{1/3}\} \\
  \le{}& C_-(\kappa)\le C_+(\kappa)
              \le C\min\{1,\kappa^{1/3}\}.
 \end{aligned} \tag{5}
$$
Both limits in §3 are nondecreasing functions in the sense of pointwise order as $\kappa$ increases. Exact elevation and speed already determine the thickness and slip under (1)–(2), even without a separate observation of direction.

There is a useful control in which the sliding coefficient is bounded below by $1/8$ in both models. Denote this restricted supremum by $W_{\rm slide}$. Then
$$
 W_{\rm slide}(\epsilon,\eta)\asymp
             \min\{\epsilon^{1/3},(\epsilon+\eta)^{1/2}\}.            \tag{6}
$$
The restriction removes the degeneracy of the local flux law; there is still an effect from lateral redistribution.

All bounds concern the full strip, not just a domain separated from the inlet and outlet. They do not use a bound on third derivatives of the surface. This is one reason for using accumulated flux as a transverse coordinate in the proof.

\newpage

## 5. Flux viewed as a function of measured speed

Eliminate $B$ using (1). For fixed $P,V$ the downstream component as a function of thickness $u$ is
$$
 f(P,V,u)=\frac{p}{t}\left(u V-\frac{t^3 u^5}5\right).
$$
It is strictly increasing on $0<u\le H_*=(V/t^3)^{1/4}$, with derivative zero at the right endpoint. The sliding coefficient is $V/(tu)^3-u$, so only this increasing branch is physical. At the true thickness,
$$
 f_u(P,V,H)=\frac{p}{t}\,t^3 H^3 B .
$$
The endpoint also occurs in the quintic inversion in [1, Eqs. (64)–(72)]. Here the flux itself is not part of the observed data.

Set $q=Q_x$, $r=P_y/p$, so $Q=(q,qr)$. All of $P,t,n,V,q,r$ have uniformly bounded values and first derivatives by (1)–(2); $p,t,q,n_x$ have strictly positive uniform lower bounds. On $[1/2,2]$ we have $-f_{uu}=4pt^2u^3\ge c>0$.

In a region with $H_1-H_2\ge h/2>0$ this gives
$$
 c h^d\le q_1-q_2+C\epsilon+A\cdot\nabla(S_1-S_2),                    \tag{7}
$$
for $d=2$ in the general case and $d=1$ under the restriction in (6). Indeed compare $f(P_1,V_1,H_1)$ first to $f(P_1,V_1,H_2)$ by concavity and the derivative at $H_1$. Then vary $V$ and $P$ at fixed $H_2$. The vector $A$ is the averaged $P$ derivative along the segment between slope vectors at fixed speed $V_2$. It has uniformly bounded value and first derivatives since $p\ge1/2$ along the segment. No derivative of a small data difference is estimated pointwise here.

\newpage

## 6. A common test along one set of streamlines

By conservation and the inlet condition, on the universal cover there is a function $\psi$ with
$$
 \partial_y\psi=q_1,\quad \partial_x\psi=-q_1 r_1,\quad
              \psi(x,y+1)=\psi(x,y)+4/5 .
$$
Indeed equality of mixed derivatives is the steady equation, and the flux integral in $y$ is constant. This function has uniformly bounded first and second derivatives. At each $x$, $y\mapsto\psi$ is a diffeomorphism of circles of circumferences one and $4/5$, with derivative and inverse derivative uniformly bounded.

Fix a transverse label $s_0$. Use a smooth nonnegative periodized bump $\phi$ in label space, of integral one, supported within distance $a$ of $s_0$, with derivatives of orders $j=0,1,2$ bounded by $C_j a^{-1-j}$. Here $0<a<1/10$. Define
$$
               I(x)=\int\phi(\psi)(q_2-q_1)\,dy ,
$$
integrating over one transverse period. Clearly $I(0)=0$. Differentiating and integrating by parts gives
$$
             I'(x)=\int\phi'(\psi) q_1 q_2 (r_2-r_1)\,dy .            \tag{8}
$$
In particular the apparently unknown change of coordinates between the two flows does not occur.

Since $r=n_y/n_x$ with $n_x$ bounded below, $|r_2-r_1|\le C\eta$. The measure of the transverse support is at most $Ca$. It follows that
$$
                      \sup_x |I(x)|\le C\eta/a .                     \tag{9}
$$
In particular equal direction data enforce equal flux everywhere, by shrinking the test support or using (8) for arbitrary periodic functions.

\newpage

## 7. A second bound from elevation alone

There is an alternative to (9). Since $r(P)=P_y/p$, write
$$
             r_2-r_1=D\cdot\nabla(S_1-S_2)
$$
where $D$ is the average gradient of $r$ on the segment from $P_1$ to $P_2$. As in §5, $D$ and its first derivatives are bounded. Integrate (8) from zero to $x$ and move the derivative onto the vector field
$$
                  Z=\phi'(\psi) q_1 q_2 D .
$$
The resulting boundary terms at zero and $x$ are bounded by $C\epsilon/a$, since $|Z|\le C/a^2$ and the transverse support has length at most $Ca$. There is no transverse boundary contribution. The integral of $|\nabla\cdot Z|$ over the intervening region is at most $C/a^2$ by the support estimate and $|\nabla\cdot Z|\le C/a^3$. We obtain
$$
                      \sup_x|I(x)|\le C\epsilon/a^2 .                \tag{10}
$$

The distinction is physical: an unmeasured change in flow direction has to be inferred from the elevation difference. In this argument that costs one extra derivative of the localized transverse average. Bounding the direction difference by an interpolation estimate for noisy gradients before using (9) would give a weaker rate.

The construction of $\psi$ is also useful for regularity. If a general velocity field were used to propagate a test function, the two derivatives needed in (10) could require higher derivatives of that velocity. Here $\nabla\psi$ itself is a rotation of a flux with first derivatives bounded by the prior.

\newpage

## 8. From flux to pointwise thickness

Let $h=\|H_1-H_2\|_\infty>0$. Exchange labels if necessary so $H_1-H_2=h$ at $(x_0,y_0)$. Use $s_0=\psi(x_0,y_0)$ and $a=\delta h$ for a sufficiently small fixed positive $\delta$.

Choose a smooth nonnegative average $\chi$ on $[0,1]$ of integral one supported within $a$ of $x_0$, with $\|\chi\|_\infty\le C/a$, $\|\chi'\|_\infty\le C/a^2$. Restricting and renormalizing a symmetric bump positive near zero works even at an endpoint. Throughout the support of $\chi\phi(\psi)$,
$$
 |x-x_0|+\operatorname{dist}(y,y_0)\le C a
$$
by the bounds in §6. Hence $H_1-H_2\ge h/2$ there by the gradient bounds and our choice of $\delta$. The integral of the weight is bounded above and below by positive constants by changing from $y$ to $\psi$.

Integrate (7) against this weight. The flux term is bounded by $\sup|I|$. Integrate the last term by parts. The $L^1$ norm of the differentiated weight and the integrals of its boundary traces are at most $C/a$, so the cost is $O(\epsilon/a)$. Thus
$$
 h^d\le C\left[\frac\epsilon h+
                    \min\left\{\frac\eta h,\frac{\epsilon}{h^2}\right\}\right].
$$
Since $h\le3/2$, this implies
$$
          h\le C\min\{\epsilon^{1/(d+2)},(\epsilon+\eta)^{1/(d+1)}\}. \tag{11}
$$
This proves both upper bounds. With exact elevation and speed, one can use arbitrarily small $\epsilon$ and $\eta=2$. Once $H$ agrees, $B$ agrees by (1).

\newpage

## 9. An ambiguity with identical directions

To attain the $\epsilon^{1/(d+1)}$ obstruction, take a straight reference flow with $H_0=1$ and constant $B_0$. Use $B_0=0$ in the general case or $1/4$ for (6). Set
$$
 P_0=(p_0,0),\quad p_0^3=\frac{4/5}{4/5+B_0},\qquad
 V_0=p_0^3(1+B_0),\qquad S_0=-p_0 x.
$$
Now vary thickness with $x$ only, retaining the same speed and constant flux. Solve directly for the positive longitudinal slope $p$ and slip:
$$
 p^3=\frac{5(V_0 H-4/5)}{H^5},\qquad B=\frac{V_0}{p^3H^3}-H .
$$
These functions are smooth near one. For $B_0=0$,
$$
             B=\frac{4H(1-H)}{5H-4},\qquad
             p^3=1-10(H-1)^2+O((H-1)^3).
$$
Thus $B\ge0$ just below one. In the case $B_0=1/4$ all the value restrictions have slack, and $|p-p_0|\le C|H-1|$.

Choose a smooth nonnegative bump $F$ of maximum one supported in $(-1,1)$, and put
$$
 H=1-\ell A F((x-1/2)/\ell),\qquad
 S(x)=-\int_0^x p(H(v))\,dv .
$$
For sufficiently small fixed $A>0$ and all sufficiently small $\ell$, the three derivative bounds hold by the chain rule and the bounded derivatives of $p,B$ with respect to thickness. Direction and speed agree exactly. The height error is at most $C\ell^{d+1}$ by integration over a length $2\ell$. Choosing $\ell$ a small fixed multiple of $\epsilon^{1/(d+1)}$ gives the stated obstruction at every direction tolerance.

\newpage

## 10. Transverse redistribution with exactly conserved mass

Next let $m$ be a positive integer, $\ell=1/(2\pi m)$ and $\theta=y/\ell$. For either sign $\sigma=\pm1$ take
$$
 S_\sigma=-p_0 x+\sigma A p_0\ell^{d+2}\cos\theta,\qquad
 r_\sigma=\sigma A\ell^{d+1}\sin\theta.
$$
Here $p_0$ is the positive reference slope of §9, and $r_\sigma$ is exactly the ratio of slope components. The derivative constraints on $S$ hold for all sufficiently small $\ell$ since $p_0$ is interior and the Hessian norm is at most $A p_0\ell^d$.

Put $z=\sigma A x\ell^d$ and
$$
 q_\sigma=\frac{4/5}{\cosh z+\sinh z\cos\theta},\qquad
 Q_\sigma=(q_\sigma,q_\sigma r_\sigma).
$$
The denominator is positive and $q_\sigma(0,y)=4/5$. To check the equation $\partial_x q_\sigma+\partial_y(q_\sigma r_\sigma)=0$, divide through by $\sigma A\ell^d(4/5)$ and multiply by the squared denominator. The result is
$$
 -\sinh z-\cosh z\cos\theta+
       \cos\theta(\cosh z+\sinh z\cos\theta)+\sinh z\sin^2\theta=0 .
$$
Thus this is an exact flux for the given direction, before any expansion. Two opposing ripples obey
$$
 \|\delta S\|_\infty=2A p_0\ell^{d+2},\qquad
 \|\delta n\|_\infty\le 2A\ell^{d+1}.
$$
We will prescribe a common speed for the two surfaces, recover thickness and slip and show a thickness difference of order $\ell$. The arguments also check admissibility of the nonlinear inverse branch over the whole strip.

\newpage

## 11. Near the no-slip endpoint

For $d=2$, set $p_0=1$, $A=1/4$ and give both models speed $V=1+2\ell^2/5$. Suppress the subscript $\sigma$ for the moment. Then $t=\sqrt{1+r^2}$ and the required thickness solves
$$
              V H-t^3 H^5/5=q t .                                  \tag{12}
$$
At the maximum $H_*=(V/t^3)^{1/4}$ the excess of the left side over the right is
$$
 \frac45 V H_*-qt
    =\ell^2\left(\frac25+\frac45\sigma A x\cos\theta\right)
         +O(\ell^4).
$$
In this calculation and below smooth errors may be differentiated in the slow coordinate $x$ and the independent phase coordinate $\theta$. This follows directly by Taylor expansion on the compact parameter set $[0,1]\times(\mathbb R/2\pi\mathbb Z)$; the fast derivative in $y$ will be taken separately.

Set $H=H_*-\ell Y$. After dividing the difference in (12) by $\ell^2$ it extends smoothly to $\ell=0$ with value
$$
        \frac25+\frac45\sigma A x\cos\theta-2Y^2 .
$$
The positive root
$$
       Y_\sigma^0=\sqrt{1/5+\sigma x\cos\theta/10}
$$
is in $[\sqrt{0.1},\sqrt{0.3}]$. The derivative with respect to $Y$ is bounded away from zero there. The implicit function theorem uniformly on the compact parameter set gives a smooth branch $Y=Y_\sigma^0+O(\ell)$ with these same first-derivative estimates. Since $H<H_*$ and $H$ stays near one, this selects precisely the physical branch.

\newpage

## 12. Slip, derivatives and thickness contrast

Reconstruct $B=V/(tH)^3-H$. From §11,
$$
 H=1-\ell Y_\sigma^0+O(\ell^2),\qquad
 B=4\ell Y_\sigma^0+O(\ell^2).
$$
In particular $B$ is strictly positive but not bounded away from zero uniformly as the tolerance vanishes. Both gradient constraints have slack for small $\ell$. Indeed the $x$ derivatives are $O(\ell)$, and after replacing $\partial_y$ by $\ell^{-1}\partial_\theta$ the two $y$ derivatives are
$$
      -\partial_\theta Y_\sigma^0+O(\ell),\qquad
        4\partial_\theta Y_\sigma^0+O(\ell).
$$
Their larger leading magnitude satisfies
$$
             4|\partial_\theta Y_\sigma^0|
                 \le\frac{1}{5\sqrt{0.1}}<1 .
$$
Equations (1) and (2) are therefore satisfied everywhere by both triples. At the outlet and phase zero, i.e. $x=1,y=0$,
$$
          H_- - H_+
                 =(\sqrt{0.3}-\sqrt{0.1})\ell+O(\ell^2).           \tag{13}
$$
At this point the flow directions actually agree. The contrast is possible because the directions nearby differ; these differences focus flux into one region and spread it out in the other.

The use of a speed slightly above one was deliberate. The pointwise capacity $4V H_*/5$ must cover both possible fluxes. At $V=1$, $t=1$ and $x=1,y=0$ the larger required flux exceeds the capacity, making that proposed pair inadmissible. The common shift in speed costs nothing in (3), which constrains differences between the two records.

\newpage

## 13. Positive sliding and assembly of the bounds

For (6) take $d=1$, $B_0=1/4$ and $p_0,V_0$ from §9. Set $V=V_0$ for both transverse ripples in §10. At $\ell=0$ we solve $f(P,V_0,H)=q$ by $H=1$, with derivative $p_0^3 B_0>0$. For fixed $A>0$ the smooth inverse yields
$$
     H_\sigma=1-\ell\frac{4\sigma A x\cos\theta}{5 p_0^3 B_0}
                                      +O(\ell^2).
$$
Indeed the projection and slope magnitude change by $O(\ell^4)$, whereas $q$ has the indicated first-order change. The reconstructed $B_\sigma$ is $B_0+O(\ell)$ and its first-order coefficient is a constant times $\sigma A x\cos\theta$. As in §§11–12 these expansions hold with the slow and phase derivatives. Thus the $x$ derivatives tend to zero and the $y$ derivatives have leading bounds $C A$ with $C$ independent of $A$. Choose $A$ small and fixed, then take $\ell$ small. This ensures all derivative and value bounds including $B\ge1/8$. Again there is thickness contrast at least a fixed multiple of $\ell$ at $(1,0)$.

For either $d$, if $\eta>0$, put
$$
 R=\min\{(\epsilon/(2A p_0))^{1/(d+2)},
                         (\eta/(2A))^{1/(d+1)}\}.
$$
Take $m=\lceil1/(2\pi R)\rceil$. Then $\ell\le R$ and $\ell/R\to1$ uniformly as $\epsilon\to0$. This gives a lower bound of order $R$. Combine with §9: for $\eta\ge\epsilon$ use the ripples, and for $\eta<\epsilon$ use the straight profile. Together with (11) this proves (4) and (6). Taking $\eta=\kappa\epsilon^{3/4}$ in (13) gives (5) without rounding loss.

\newpage

## 14. A stronger explicit lower bound

The choice in §11 leaves slack. We can improve (5) analytically by approaching the boundary of admissibility, without requiring a smooth square root at zero. With $d=2$ take
$$
        0<A<5/16,\qquad V=1+D\ell^2,\qquad D>4A/5 .
$$
The same derivation works with $(Y_\sigma^0)^2=D/2+(2/5)\sigma A x\cos\theta$. Its minimum is positive for fixed parameters. To verify the derivative constraint, put $u=\sigma x\cos\theta$. Since $x^2\sin^2\theta\le1-u^2$,
$$
  (4\partial_\theta Y_\sigma^0)^2
   \le \frac{16 A^2(1-u^2)/25}{D/2+(2/5)A u}
   \le \frac{8A}5 (1-u)\le \frac{16A}5<1.
$$
At $u=-1$ the first numerator vanishes and the estimate holds directly. With the same integer rounding as in §13 this gives
$$
 \begin{aligned}
 C_-(\kappa)\ge{}&
 \left(\sqrt{D/2+2A/5}-\sqrt{D/2-2A/5}\right)\\
 &\qquad \times\min\{(2A)^{-1/4},(\kappa/(2A))^{1/3}\}.
 \end{aligned}
$$
Take $D$ down to $4A/5$ and then $A$ up to $5/16$. This yields
$$
 \boxed{C_-(\kappa)\ \ge\
          \tfrac12\min\{(8/5)^{1/4},(8\kappa/5)^{1/3}\}.}           \tag{14}
$$
These are limits of inequalities after taking the small-error limit with fixed $A,D$. No uniform implicit-function bound up to the singular endpoint is being used.

\newpage

## 15. What would determine the crossover?

Each of $C_-,C_+$ is continuous on $(0,\infty)$. For $0<\kappa_1<\kappa_2$ we have, for either choice of sign,
$$
 C_\pm(\kappa_1)\le C_\pm(\kappa_2)
                \le(\kappa_2/\kappa_1)^{1/3} C_\pm(\kappa_1).
$$
Indeed for the second inequality increase $\epsilon$ to $\epsilon'=\epsilon(\kappa_2/\kappa_1)^{4/3}$ keeping the same direction tolerance. The set of admissible pairs can only grow, and the normalization changes by the factor shown. Consequently rational evaluations with error bounds suffice for all real parameters in §3. Also $C_\pm(\kappa)/\kappa^{1/3}$ is nonincreasing. Each function tends to a finite positive limit at infinity and the corresponding quotient tends to a finite positive limit at zero by (5).

The constructions and the upper estimate leave two different potential losses. We used a straight reference surface with a transverse corrugation of fixed shape. More general pairs could exploit variation of the background speed or curvature of the reference streamlines. Conversely, the integral test used the slope difference in (7) and the flux discrepancy in (8) by separate estimates. Both involve derivatives of the same height difference. It is unclear whether their extremal profiles are compatible.

A proposed answer could give a limiting variational problem and prove both a compactness upper bound for all sequences and approximating admissible triples for its profiles. Optimizing a chosen sinusoid alone gives only a lower bound. In particular we do not conjecture that the kink of (14) must occur in the true function.

\newpage

## 16. Whole-strip checks for the explicit pair

The supplied interval calculation concerns the specific smooth examples of §§10–12, not the parameter limits in §14. For $A=1/4$ the negative sign is a transverse translation of the positive sign by half a period. For each example take the whole box $0\le x\le1$, $-1\le\sin\theta,\cos\theta\le1$, treating the two trigonometric ranges independently and using $0\le\sin^2\theta\le1$. With $V$ as in §11 and $F(u)=Vu-t^3u^5/5-qt$, the script brackets the root by
$$
          F(H_*-0.56\ell)<0<F(H_*-0.30\ell).
$$
The derivative is positive throughout the bracket. Implicit differentiation gives
$$
  (V-t^3H^4)\nabla H=t\nabla q+(q+3t^2 H^5/5)\nabla t,\qquad
  B=V/(tH)^3-H.
$$
Checking both values and derivatives over this box yields the following upper bounds on gradients. The last column encloses the thickness contrast at $(1,0)$ divided by $\ell$; there the fluxes are exactly $(4/5)e^{\mp A\ell^2}$ and bisection suffices.

$$
\begin{array}{r|rr|c}
 m&|\nabla H|&|\nabla B|&(H_- - H_+)/\ell\\\hline
   8&0.169&0.697 &[0.233490,0.233491]\\
  32&0.168&0.674 &[0.231992,0.231993]\\
 128&0.167&0.669 &[0.231619,0.231620]\\
 512&0.167&0.668 &[0.231525,0.231526]
\end{array}
$$

Direct wide-interval evaluation of $\cosh z$ initially failed to resolve a sign. Using $\cosh z=1+2\sinh^2(z/2)$ preserves the small quadratic scale. Tripling the original amplitude fails the root bracket. The code uses 192-bit Arb arithmetic.

\newpage

## 17. Independent transport calculation

For the same examples, instead of the hyperbolic formula for $q$, follow a transverse phase $\theta$ along a flowline. If $J$ denotes the derivative of $\theta$ with respect to inlet phase, integrate
$$
    \frac{d\theta}{dx}=\sigma A\ell^2\sin\theta,\qquad
    \frac{dJ}{dx}=\sigma A\ell^2\cos\theta\,J,\qquad J(0)=1 .
$$
Flux conservation in a narrow tube gives $q=(4/5)/J$. For each sign and frequency the second script uses 32 inlet phases and 11 longitudinal samples. At each sample it reconstructs the thickness using the original flux and the slip computed from speed:
$$
            t^2 H^4(4H/5+B)=q,\qquad B=V/(tH)^3-H .
$$
This provides an independent implementation of the saturation branch and a check of the power of $t$ associated with projection onto the downstream axis.

The 2,816 comparisons with the formula of §10 gave maximum absolute flux difference below $3\times10^{-16}$ in our run. The scaled contrasts from the direct integration fall within the displayed intervals. These comparisons are numerical; the uniform bounds come from §16 and the limiting bounds from the proof. A symbolic calculation checks the flux equation and rejects reversal of the transverse component alone. The opposite pair in §10 reverses both the tilt and the focusing of the flux.

Both checks use smooth data at the inlet. Even though the inlet flux is prescribed exactly, the inlet elevation profile may change within the tolerance in (3). If one were to supply that profile exactly, or prescribe a common bed near the outlet, that would introduce new constraints on admissible pairs. The question does not do so.

\newpage

## 18. Sources and scope

**[1]** E. K. McGeorge, M. Moyers-Gonzalez, P. L. Wilson and M. Sellier, [*An augmented Lagrangian algorithm for recovery of ice thickness in unidirectional flow using the Shallow Ice Approximation*](https://doi.org/10.1016/j.apm.2022.03.001). Equation numbers here refer to [arXiv:2108.00854v1](https://arxiv.org/abs/2108.00854v1). See especially Eqs. (7), (10)–(13) and the inversion in Eqs. (60)–(72). They identify the minimum of the polynomial at zero slip and use the physical branch. We use that algebra and estimate the effect of surface errors before the flux is known.

**[2]** McGeorge et al., [*Bedrock reconstruction from free surface data for unidirectional glacier flow with basal slip*](https://doi.org/10.1007/s00707-020-02845-x), [preprint](https://arxiv.org/abs/2006.13310). Their conclusion discusses sensitivity and the question of more general uniqueness. Our steady strip, common inlet and worst-case pairwise tolerances specify a distinct target.

**[3]** H. Ockenden, R. G. Bingham, A. Curtis and D. Goldberg, [*Inverting ice surface elevation and velocity for bed topography and slipperiness beneath Thwaites Glacier*](https://doi.org/10.5194/tc-16-3867-2022), §2 and Fig. 1. They describe the importance of orientation relative to flow for resolution in a different inversion model.

**[4]** G. Cheng, N. Kirchner and P. Lötstedt, [*The Cryosphere* 15, 715–742](https://doi.org/10.5194/tc-15-715-2021), study basal perturbation sensitivity with full Stokes and shallow-shelf models. C. A. O. Schelpe and G. H. Gudmundsson, [*The Cryosphere* 20, 6003–6020](https://doi.org/10.5194/tc-20-6003-2026), study joint inversion for slipperiness and effective viscosity. We fix the rheology, vary bed and slip, and ask about a nonlinear worst-case limit. The exponents here are not asserted for those other models.
