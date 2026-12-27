# Consistently with CH, an aleph_2-chromatic graph has no aleph_1-chromatic subgraph

Partial result on Erdős Problem 739 (Galvin's question), with a remark on Problem 1175 (Erdős and Hajnal). Everything below is proved by hand; no step is computational. Not formalized.

## 1. Statement

chi is the chromatic number. A subgraph may lose vertices and edges.

**Theorem.** Let theta be an infinite cardinal with 2^theta = theta^+ and 2^(theta^++) = theta^+++. Put kappa = theta^+ and lambda = theta^++.
There is a forcing P which adds no new theta-sequences of ordinals and preserves all cardinals, such that in the extension there is a graph G
on lambda with chi(G) = lambda in which every subgraph Y with chi(Y) <= kappa satisfies chi(Y) <= theta.
So G has chromatic number theta^++ and no subgraph, triangle-free or not, of chromatic number exactly theta^+. Still 2^theta = theta^+.

**Corollary (theta = omega).** If ZFC is consistent, so is ZFC + CH + "2^mu = mu^+ for every infinite mu other than aleph_1" + "some graph of size and
chromatic number aleph_2 has no subgraph of chromatic number aleph_1".

*For 1175* (is there, for each uncountable kappa, a lambda such that every graph with chi = lambda has a triangle-free subgraph with chi = kappa?):
for kappa = theta^+ the cardinal lambda = theta^++ = (2^{<kappa})^+ need not work. So ZFC (if consistent) does not prove the implication
"chi(X) > 2^{<kappa} implies that X has a triangle-free subgraph of chromatic number kappa", at kappa = theta^+ for any theta as above.
*For 739* (must a graph with chi = m have subgraphs of every infinite chromatic number n < m?): the failure at (aleph_2, aleph_1) is consistent with CH. The point is that here m = theta^++ is larger than
2^{<n} = theta^+ for n = theta^+; in Komjáth's model m = aleph_2 <= 2^{aleph_0}.

## 2. What was known (what we read, and how)

- P. Komjáth, *Consistency results on infinite graphs*, Israel J. Math. 61 (1988): consistently, with 2^{aleph_0} = aleph_3, an aleph_2-chromatic graph of size aleph_2
  has no exactly aleph_1-chromatic subgraph. Read through the zbMATH review 0668.05031 (the paper itself was not opened).
- J. E. Baumgartner, *Generic graph construction*, J. Symb. Logic 49 (1984): consistently with GCH there is a graph of size and chromatic number aleph_2 all of whose subgraphs of size <= aleph_1 are countably chromatic
  (read through its abstract, the review 0573.03021 and the exposition of S. Fuchino, A. Ottenbreit Maschio Rodrigues and H. Sakai, RIMS Kôkyûroku 2042 (2017) 52-71). J. Larson's memorial article on Baumgartner (arXiv:1705.02219, section 3.13)
  calls this a negative answer to Galvin's question. We do not read it that way: the statement says nothing about subgraphs of size aleph_2, for example those obtained by deleting edges only, and under V = L graphs with the same property
  exist and do have aleph_1-chromatic subgraphs (Shelah, Sh:347, introduction and Theorem 4.1).
- P. Komjáth, *The chromatic number of infinite graphs — A survey*, Discrete Math. 311 (2011) 1448-1450, read in full. Section 2 lists the results on Galvin's question: Galvin's own (if 2^{aleph_0} = 2^{aleph_1} < 2^{aleph_2},
  some graph with chi >= aleph_2 has no *induced* subgraph with chi = aleph_1), the consistency result of 1988, Shelah's theorem under V = L, and the paper of 2002. It says nothing about the value of 2^{aleph_0} in the 1988 model and does not mention CH.
- P. Komjáth, *Subgraph chromatic number* (2002), review Zbl 1023.03044: structure of the sets of chromatic numbers of (induced) subgraphs; a ccc forcing for induced subgraphs.
- S. Shelah, *Incompactness for chromatic numbers of graphs* (Sh:347), opened: under V = L no such example of size aleph_2 exists.
- Formal Conjectures, file 739.lean: records Komjáth's model as 2^{aleph_0} = 2^{aleph_1} = 2^{aleph_2} = aleph_3, and the question under GCH as open.
- Submission rrzjvv on 1175 (DotCSV): from large cardinals, a model in which chi(X) > 2^{<kappa} does imply a subgraph as wanted, for every uncountable kappa (the site's review checked only the one-stage case: CH and the pair
  (aleph_2, aleph_1), from one measurable cardinal). That some threshold should exist is a conjecture of Erdős and Hajnal; the value 2^{<kappa} is from that submission.
- Submission 96a4h8 on 739 (J. Lopez, unverified): from a huge cardinal, a model of GCH with a positive answer to 739.

Not opened, among others: the review of Baumgartner, Foreman–Laver and Shelah in Bull. Symb. Logic 7 (2001) 539-541, and the full texts of Baumgartner 1984, Komjáth 1988 and 2002, and Komjáth's *The Erdős–Hajnal problem list* (Bull. Symb. Logic 31, 2025). One of them may already
remark on CH; we found no such statement in the sources we could open.

**Origin of the method.** Reserving a co-large set of colours for each vertex, and adding one edge between two isomorphic conditions whose common root lies below a bound for the upper vertex, goes back to Baumgartner (1984); we read it in the
exposition of Fuchino, Ottenbreit and Sakai (section 4, Lemma 4.11). Restating "no subgraph of chromatic number exactly kappa" through the edges separated by a function to kappa is in Shelah (Sh:347). Colouring, by iteration, every subgraph that must become countably chromatic is the scheme of P. Komjáth and S. Shelah,
*Forcing constructions for uncountably chromatic graphs*, J. Symb. Logic 53 (1988), Sh:303 (opened), and probably of Komjáth 1988, which we have not read. Differences from Baumgartner's conditions: one coordinate f_ξ for each
function theta^++ -> theta^+, the order clause (3), which makes initial stages complete suborders, and a fixed function c in place of ladders.

In Komjáth's model aleph_2 <= 2^{aleph_0}, so it does not refute the implication displayed in Section 1. The model below does.

## 3. Graph conditions and palettes

Fix theta, kappa, lambda as in the Theorem. Then kappa^theta = kappa and lambda^theta = lambda.
Fix c : lambda -> lambda with c(b) <= b such that C_rho = {b : c(b) = rho} has size lambda for every rho < lambda. (Partition lambda into sets Z_rho, rho < lambda, of size
lambda; let c(b) = rho if b in Z_rho and rho <= b, and c(b) = 0 otherwise.)

A *graph condition* is a = (A, E), A a subset of lambda with |A| <= theta, E a set of pairs from A, such that

  (1) if {u,v} in E and u < v, then c(v) <= u.

A *palette* for a is a pair (g, s), g : A -> theta, s : A -> [theta]^theta, such that for all x in A: g(x) is not in s(x) and |theta \ s(x)| = theta; and

  (2) if {u,v} in E and u < v, then g(u) is not in s(v).

A palette need not be a proper colouring. Call an edge *proper* for it if its ends get different g-values.
Write a' <= a if A is a subset of A', E is the restriction of E' to A, and

  (3) every palette for a extends to a palette for a' for which all edges in E' \ E are proper.

**Lemma 1.** (i) <= is transitive. (ii) Let d <= theta be a limit ordinal and (a_i : i < d) decreasing and continuous (a_i is the union of the earlier ones at limit i).
Then the union is <= every a_i. (iii) Every graph condition has a palette for which all edges are proper. (iv) Adding an isolated vertex gives a smaller condition.

*Proof.* (i) Extend twice; a new edge is new at one of the two steps, and stays proper. (ii) Given a palette for a_i, extend it successively to a_j, i <= j < d, by (3) at
successors and unions at limits; continuity makes the union a palette for a_j. The last union works, since (2) and properness concern two vertices at a time.
(iii) Split theta into X, Y, Z of size theta; let g be one-to-one into X and s(x) = Y. (iv) Give the new vertex any admissible values. QED

**Lemma 2 (copying).** Let a = (A,E), b = (B,F) be graph conditions, R = A ∩ B, with the same edges on R, and every element of R smaller than every element of (A ∪ B) \ R.
Let phi : A -> B be a bijection, the identity on R, such that {u,x} in E iff {u,phi(x)} in F for u in R, x in A \ R. Let d = (A ∪ B, E ∪ F). Then d <= a and d <= b.
If moreover α in A \ R, β = phi(α), α < β, c(β) <= α, and β has no neighbour in R, then d+ = (A ∪ B, E ∪ F ∪ {{α,β}}) is a graph condition with d+ <= a and d+ <= b.

*Proof.* (1) is clear, and the induced graphs are right because α is not in B and β is not in A. We treat d+; for d omit what concerns {α,β}.

*d+ <= a.* Let (g,s) be a palette for a, D = B \ R. For x in D put x* = phi^{-1}(x) and T_x = s(x*). If u in R is a neighbour of x, it is a neighbour of x*, and u < x*,
so g(u) is not in T_x. By recursion of length theta choose pairwise distinct ordinals g(x) in T_x and t(x,i) in T_x (x in D, i < theta), all different from g(α);
this is possible because each T_x has size theta and fewer than theta values are used before each step. Let s(x) = {t(x,i) : i < theta}, a subset of T_x.
Then g(x) is not in s(x), and theta \ s(x) contains theta \ s(x*), so has size theta. The new edges are of three kinds.
{u,x}, u in R, x in D: here u < x, g(u) is not in T_x, which contains s(x) and g(x). So (2) holds and the edge is proper.
{y,x} in D, y < x: g(y) is not in s(x) and g(y) ≠ g(x) by distinctness. {α,β}: g(α) is not in s(β) and g(α) ≠ g(β) by choice.

*d+ <= b.* Let (g,s) be a palette for b, D = A \ R, x* = phi(x), T_x = s(x*) for x in D. As |theta \ s(β)| = theta, pick e in theta \ (s(β) ∪ {g(β)}) and put g(α) = e.
Choose pairwise distinct g(x) in T_x (x in D, x ≠ α) and t(x,i) in T_x (x in D, i < theta), all different from e, and let s(x) = {t(x,i) : i < theta}.
Edges {u,x} with u in R, x in D: x ≠ α, since β, hence α, has no neighbour in R; so the argument above applies. Edges inside D: as above, e being different from all other
chosen values. {α,β}: α < β, g(α) = e is not in s(β), and e ≠ g(β). QED

## 4. The forcing

By recursion on η <= lambda^+ define P_η, and for η < lambda^+ a P_η-name f_η for a function lambda -> kappa (chosen by the bookkeeping below).
A condition of P_η is p = (a_p, S_p, (π^p_ξ : ξ in S_p)) with a_p = (A_p, E_p) a graph condition, S_p a subset of η with |S_p| <= theta,
each π^p_ξ = (g^p_ξ, s^p_ξ) a palette for a_p, and

  (4) if ξ in S_p, {u,v} in E_p and g^p_ξ(u) = g^p_ξ(v), then p|ξ forces (over P_ξ) f_ξ(u) = f_ξ(v),

where p|ξ = (a_p, S_p ∩ ξ, (π^p_ζ : ζ in S_p ∩ ξ)). Since (p|ξ)|ζ = p|ζ for ζ < ξ, p|ξ is a condition of P_ξ, so (4) is a sound recursion. Put q <= p if a_q <= a_p, S_q contains S_p, and π^q_ξ extends π^p_ξ for ξ in S_p. Let P = P_{lambda^+}.

**Lemma 3.** Let η <= lambda^+.
(a) If p in P_η, ξ <= η, q in P_ξ and q <= p|ξ, there is r in P_η with r <= p and r|ξ = q. Hence P_ξ is a complete suborder of P_η.
(b) The union of a decreasing continuous sequence of limit length d <= theta is a condition below all its terms.
(c) For x < lambda and ξ < η the sets {p : x in A_p} and {p : ξ in S_p} are dense.
(d) P_η adds no new functions from theta to the ordinals.
(e) The *decisive* conditions are dense: those p such that p|ξ decides f_ξ(x) for all ξ in S_p, x in A_p.

*Proof.* (a) Let a_r = a_q, S_r = S_q ∪ (S_p \ ξ), and for ζ in S_p \ ξ let π^r_ζ extend π^p_ζ to a_q as in (3). By induction on ζ, r|ζ is a condition and r|ζ <= p|ζ:
an edge of E_q whose ends agree under g^r_ζ is not new, so it is in E_p and p|ζ forces the equality in (4).
Incompatibility in P_ξ persists in P_η, because r <= p, q in P_η implies r|ξ <= p, q for p, q in P_ξ.
(b) By Lemma 1(ii), and by induction on ξ for (4): an instance of (4) for the union p concerns two vertices and one ξ, so it occurs in some p_i, and p|ξ <= p_i|ξ.
(c) Lemma 1(iv); for ξ use Lemma 1(iii): (4) is vacuous for a proper palette, and for later ζ it holds as the condition got stronger.
(d) Decide the values one at a time along a continuous sequence of length theta and use (b).
(e) If p, ξ in S_p, x in A_p are given, take q <= p|ξ deciding f_ξ(x) and apply (a). Repeat theta times, continuously, with a bookkeeping that treats every
pair (ξ,x) that ever occurs; the union is decisive. QED

For decisive p let γ^p_ξ(x) be the value that p|ξ forces for f_ξ(x).

**Lemma 4 (amalgamation).** Let p, q in P_η be decisive, S = S_p ∩ S_q, and let phi : A_p -> A_q be as in Lemma 2 for a_p, a_q. Assume that for ξ in S and x in A_p
the values of g_ξ, s_ξ and γ_ξ at x (for p) and at phi(x) (for q) are equal. Then p and q have a common extension r with a_r = d. If α, β are as in Lemma 2, they have a
common extension r with a_r = d+; then {α,β} in E_r.

*Proof.* Take the second case. Let S_r = S_p ∪ S_q. For ξ in S let π^r_ξ = π^p_ξ ∪ π^q_ξ; these agree on R as phi is the identity there. This is a palette for d+: for the edge
{α,β}, g_ξ(α) = g_ξ(β), which is not in s_ξ(β). For ξ in S_p \ S let π^r_ξ extend π^p_ξ as in (3), using d+ <= a_p; similarly for S_q \ S.
By induction on ξ, r|ξ is a condition below p|ξ and q|ξ. To check (4) at ξ, let {u,v} be an edge whose ends agree under g^r_ξ.
If ξ is not in S, the edge is an old edge of p (or of q), and (4) for p (or q) applies. If ξ in S and the edge is in E_p or E_q, the same holds.
If ξ in S and the edge is {α,β}, then p|ξ forces f_ξ(α) = γ^p_ξ(α), q|ξ forces f_ξ(β) = γ^q_ξ(β), and these are equal; r|ξ is below both. QED

**Lemma 5.** P_η has the lambda-chain condition.

*Proof.* Let p_i (i < lambda) be conditions, decisive without loss of generality. For i < lambda of cofinality theta^+, A_{p_i} ∩ i is bounded in i. By Fodor's lemma and since a set of size
<= kappa has at most kappa^theta = kappa subsets of size <= theta, there are a stationary set I and R with A_{p_i} ∩ i = R for i in I; shrink I so that A_{p_i} is a subset of j for i < j in I.
As mu^theta < lambda for mu < lambda, the Delta-system lemma lets us assume that the S_{p_i} (i in I) form a Delta-system with root S.
Each p_i has a type: the order type of A_{p_i}, and the images under the collapse of A_{p_i} of R, E_{p_i} and g_ξ, s_ξ, γ_ξ for ξ in S. There are at most kappa^theta = kappa types.
Two i < j in I with the same type satisfy Lemma 4 (first case) with phi the order isomorphism; it is the identity on R because R is an initial segment of both sets. QED

*Bookkeeping.* For η < lambda^+ we have |P_η| <= lambda, so by Lemma 5 there are at most 2^lambda = lambda^+ nice P_η-names for functions lambda -> kappa. Choose the names f_ξ so that every nice
P_η-name, η < lambda^+, is some f_ξ with ξ >= η. A nice P-name for such a function involves at most lambda conditions, so it is a P_η-name for some η < lambda^+. Hence **every function
lambda -> kappa in the extension by P is the interpretation of some f_ξ.**

*Cardinals.* Those <= kappa are preserved by Lemma 3(d), those >= lambda by Lemma 5. Also 2^theta = theta^+ persists by Lemma 3(d).
If GCH holds in the ground model, then |P| = lambda^+ and counting nice names gives 2^mu = mu^+ in the extension for all infinite mu ≠ theta^+.
(2^{theta^+} = theta^+++ there: the g_ξ restricted to theta^+ are pairwise different by genericity.)

## 5. Proof of the Theorem

Let H be P-generic, G = (lambda, union of E_p for p in H), and g_ξ the union of the g^p_ξ. Because a_q <= a_p requires the induced graph to be unchanged, E_p is the restriction of G to A_p.

**5.1. Subgraphs of chromatic number <= kappa.** Let Y be a subgraph of G with a proper colouring by kappa colours; extend it to f : lambda -> kappa. Let f be the interpretation of f_ξ.
If {u,v} is an edge of G with f(u) ≠ f(v), take p in H with u, v in A_p and ξ in S_p. If g_ξ(u) = g_ξ(v), then by (4) p|ξ forces f_ξ(u) = f_ξ(v); as p|ξ is in H, f(u) = f(v),
a contradiction. So g_ξ properly colours, with theta colours, all edges of G whose ends have different f-values, in particular Y. Hence chi(Y) <= theta.

**5.2. chi(G) = lambda.** Suppose p* forces that h : lambda -> kappa is a proper colouring of G. For β < lambda choose a decisive p_β <= p* with β in A_{p_β} which decides h(β), say as i_β.

*First thinning.* Fix rho < lambda and enumerate C_rho increasingly as β(ε), ε < lambda, so β(ε) >= ε. Apply Fodor's lemma as in Lemma 5 to the sets A_{p_{β(ε)}} ∩ ε, ε of cofinality theta^+, and the
Delta-system lemma. We get X_rho, a subset of C_rho of size lambda, and sets R_rho, S_rho such that for different β, β' in X_rho: A_{p_β} ∩ A_{p_β'} = R_rho; R_rho lies below the rest of A_{p_β};
β is not in R_rho; S_{p_β} ∩ S_{p_β'} = S_rho. We also get that all p_β, β in X_rho, have the same type t_rho. The type now records: the order types of A_{p_β} and S_{p_β}; the positions in them
of R_rho, β and S_rho; E_{p_β} and all the g_ξ, s_ξ, γ_ξ, ξ in S_{p_β}, collapsed in both coordinates; and i_β. There are at most kappa types.

*Second thinning.* In the same way (Fodor's lemma for the sets R_rho ∩ rho, cf(rho) = theta^+, then the Delta-system lemma for the S_rho) find a set Σ of size lambda
of ordinals rho < lambda and sets R_0, S_0 such that for rho < rho' in Σ: R_rho ∩ rho = R_0; R_rho is a subset of rho';
S_rho ∩ S_rho' = S_0; t_rho = t_rho'; and the positions of R_0 in R_rho and of S_0 in S_rho do not depend on rho. Fix rho < rho' in Σ. Then R_rho ∩ R_rho' = R_0.

*Choice of α and β.* The sets A_{p_α} \ R_rho (α in X_rho) are pairwise disjoint, and so are the sets S_{p_α} \ S_rho. So all but at most theta many α in X_rho satisfy A_{p_α} ∩ R_rho' = R_0 and
S_{p_α} ∩ S_rho' = S_0. Choose such an α > rho'. In the same way choose β in X_rho' with β > α, A_{p_β} ∩ A_{p_α} = R_0 and S_{p_β} ∩ S_{p_α} = S_0.

*Lemma 4 applies to p_α, p_β.* R_0 is an initial segment of A_{p_α}: its elements are below rho, those of R_rho \ R_0 are >= rho, and the rest of A_{p_α} is above R_rho. Likewise for β.
Let phi : A_{p_α} -> A_{p_β} be the order isomorphism. Since the types and the positions agree, phi is the identity on R_0, is a graph isomorphism, maps α to β, and matches
g_ξ, s_ξ, γ_ξ for ξ in S_0 (such ξ has the same position in S_{p_α} and in S_{p_β}). Finally α < β, c(β) = rho' <= α, and β has no neighbour in R_0: such a neighbour u would satisfy
u < β and u < rho <= rho' = c(β), against (1). Neither α nor β is in R_0.

So there is r below p_α and p_β with {α,β} in E_r. It forces that {α,β} is an edge of G and h(α) = i_α = i_β = h(β), although r <= p*. Contradiction. Hence chi(G) > kappa, so chi(G) = lambda. QED

*Proof of the Corollary.* Start from a model of ZFC + GCH and take theta = omega. QED

## 6. Limits

- This does **not** solve 1175. A negative answer needs one kappa for which every lambda fails in the same model. Here failure is shown only at lambda = kappa^+.
- What is missing: colourings with theta colours when the conditions have size > theta (Lemma 2 needs |A| <= theta), to treat lambda > kappa^+; and an idea for lambda = Theta^+ with Theta a
  singular strong limit. Our forcing adds a separate colouring g_ξ for each f_ξ : lambda -> kappa, which makes 2^{kappa} >= 2^{lambda}.
- For the same reason 2^{aleph_1} = aleph_3 in the Corollary, so the question whether GCH implies a positive answer to 739 is untouched.
