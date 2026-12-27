# 1175 - working notes (nothing claimed)

Question: for each uncountable kappa, is there lambda such that every graph with chi = lambda has a triangle-free subgraph with chi = kappa (exactly)?
Known: DotCSV submission rrzjvv (18 Dec 2026): consistent YES for all kappa (from an inaccessible limit of measurables; the referee
checked only the one-stage engine). Komjath 1988 (as cited there): consistent failure for the pair (aleph_2, aleph_1). Land: failure on the
diagonal lambda = kappa = aleph_1 in ZFC (as cited there, to be opened).
What would settle it: a model with ONE kappa for which EVERY lambda fails. With the consistent YES this gives independence.

## Tools found (by hand)
A. Reformulation: G has no subgraph with chi exactly aleph_1 iff for every f: V(G) -> omega_1 the graph
   G_f = { uv in G : f(u) != f(v) } is countably chromatic. (If Y in G has a proper colouring f with aleph_1 colours, Y is in G_f.) Hereditary, closed under disjoint union.
B. Finite-condition forcing: add a generic graph G on tau (tau regular >= aleph_2) with finite conditions and iterate, with finite supports, finite partial
   colourings of G_f for all f. The poset is Knaster (amalgamate with no cross edges). chi(G)=tau: take p_alpha deciding h(alpha), make them
   isomorphic over a root with the SAME decided values f_xi(alpha) (aleph_1 < tau), then add the single edge alpha-beta: it is not an edge of
   any G_{f_xi} concerned, so the amalgam is a condition, and h(alpha)=h(beta). Contradiction.
   Gives: consistently, every lambda in [aleph_2, 2^omega] fails for kappa=aleph_1, simultaneously.
C. Wall: lambda > 2^omega. With conditions of size < nu (nu > omega) a new vertex may see all omega colours. Restricting to host graphs whose
   small closed sets have finite outside traces does not work: such graphs have chromatic number <= aleph_1 under GCH (strongly almost
   disjoint families are essentially disjoint). One needs infinite traces with controlled colours plus a tree-of-conditions argument.

## Session 2 (27 Dec 2026)
Opened: Shelah Sh:347 (scan). Thm 4.1 (V=L): G on regular lam, chi(G)>=theta, all G|alpha of chi<theta => a subgraph of chi exactly theta.
Quotes Komjath [10] for the independence of "an aleph_2-chromatic graph has an aleph_1-chromatic subgraph".
MaRDI review of Komjath 1988 (search result only): his model has 2^omega = aleph_3.

### Why the full negative answer is out of reach with this method (obstacle named)
For kappa=aleph_1 all lambda must fail at once. A generic colouring for each f: lambda->omega_1 needs an active nu<lambda with 2^nu=2^lambda.
Fodor on the class of singular strong limits Theta: nu(Theta^+)<Theta is impossible for a stationary class, so lambda=Theta^+ (Theta singular strong
limit) needs 2^Theta>Theta^+ on a club class of Theta (global failure of SCH, Radin type) or a different idea. MISSING STEP.

### New forcing (candidate partial theorem T)
theta infinite, 2^theta=theta^+, 2^(theta^++)=theta^+3. V=theta^{++}, c: V->V, c(b)<=b, every value taken theta^{++} times.
Conditions: graph on A in [V]^{<=theta} with u<v adjacent => c(v)<=u; set S of <=theta coordinates; for xi in S a palette (g_xi,s_xi):
g: A->theta, s(x) in [theta]^theta, co-large, g(x) notin s(x), and g(u) notin s(v) for each edge u<v; if g_xi(u)=g_xi(v) on an edge then
p|xi forces f_xi(u)=f_xi(v).  Order: also demand that EVERY palette on the smaller graph extends with all new edges properly coloured
(this gives projections P_eta <| P_xi). Copies over a root R that is an initial segment amalgamate, with or without one new edge a-b,
if N(b) misses R (true when R is below c(b)): two-level Delta-system (first c-value rho, then b in c^{-1}(rho)).
CLAIM T: forces chi(G)=theta^{++} and every subgraph with chi<=theta^+ has chi<=theta. So (lambda,kappa)=(theta^{++},theta^+) fails with 2^theta=theta^+.
In particular CH + aleph_2-chromatic graph with no aleph_1-chromatic subgraph.
Not done: omega colours with uncountable conditions (kappa=aleph_1, lambda>2^{aleph_1}); the sparse choice in the copy lemma needs |A|<=theta.

## Session 2, outcome
- CLAIM T is now proved by hand: PROOF.md. The amalgamation (Lemma 2) and the two-step thinning (5.2) were re-read quantifier by quantifier by the same author (no independent reader).
- Order (3) must ask that EVERY palette extends, otherwise P_xi is not a complete suborder of P_eta. For theta > omega only continuous sequences have lower bounds; that is all the proof uses.
- Overlap: the statement without "triangle-free" is Problem 739 (Galvin). Its page has submission 96a4h8 (positive side, huge cardinal, UNVERIFIED). Under GCH 739 stays open; an attempt to
  make conditions of size theta^+ (to keep GCH) failed: the common root is no longer an element of the submodel, and a fixed set of theta^+ indices lets a name for a colouring read the "eventual colour".

## Prior-work queries (27 Dec 2026), full output in logs/
- prior.py: 'Erdős Problem 1175', '"1175" AND (Erdős OR Erdos)', 'triangle-free subgraph uncountable chromatic number', 'subgraphs of prescribed chromatic number infinite graph',
  '"chromatic number" AND "aleph_1" AND subgraph', 'Galvin problem chromatic numbers of subgraphs uncountable', 'uncountably chromatic graph forcing continuum hypothesis subgraph'
  -> Yi Yu's Zenodo notes on 1175 (positive results under rank/clique restrictions); nothing on failure with CH.
- prior.py: 'Erdős Problem 739', '"739" AND (Erdős OR Erdos)', 'chromatic spectra of subgraphs infinite graphs', 'aleph_2-chromatic graph no aleph_1-chromatic subgraph',
  'Galvin chromatic number subgraph consistency GCH' -> Yi Yu 24733674, 24733751 (GCH, singular n: positive), 24803116; nothing on failure with CH. Abstracts of 24733751 and 24731672 read.
- prior.py: 'chromatic interpolation graphs', 'Galvin interpolation chromatic number continuum hypothesis', '"no subgraph" AND "chromatic number" AND "continuum hypothesis"',
  'Komjáth consistency infinite graphs CH aleph_2 chromatic' -> DataCite: nothing. OpenAlex: HTTP 429 on all; retried later, 429 again. NOT COMPLETED.
- arXiv API, 4 queries (logs/prior_arxiv.txt); GitHub repositories, 5 queries: only Javilop/erdos-739-*. zbMATH reviews 0668.05031 and 1023.03044 read.
- research.luminaryoddities.org: home page only; its search was not used (robots.txt closes the search URLs).

## Doubts
- MAIN RISK for novelty: several texts were not opened (Komjáth 1988, 2002, 2025; Baumgartner 1984; the 2001 review in Bull. Symb. Logic; Galvin 1973; Foreman-Laver 1988). One of them could remark that the construction works with CH.
- The proof has been read by one separate referee agent, not by a human mathematician.

## After the referee report (27 Dec 2026, 13:35)
- A separate referee agent checked the proof line by line and found no gap. Corrections applied: Larson's sentence on Baumgartner's model, credit to Baumgartner for the method, the scope of the review of rrzjvv, list of unread sources.
- To be filed under 739 only. 1175 is a remark.
- The 2011 survey (doi 10.1016/j.disc.2010.11.004) was downloaded by Daniel Seijo and read in full by the coordinating session on 27 Dec 2026, 14:25: it does not mention CH in connection with Galvin's question.
- The exposition of Fuchino, Ottenbreit and Sakai (section 4), Larson's section 3.13 and the statements of Sh:303 were opened by the referee agent and again by the coordinating session. Sh:347 was read by the writing session and the referee.
- OpenAlex: the lists of works citing Komjáth 1988 (13) and Baumgartner 1984 (15) were read by title only; no title suggests a version with CH. Text queries kept returning HTTP 429.
- GitHub, 27 Dec 2026, 14:30 (ghprior.sh 739): opened lefttosolve2/open-math-agents (Lean proof of Galvin's theorem for induced subgraphs), oneski/left-to-solve-dossiers (its dossier) and rjwalters/lean-genius (Komjáth's theorem taken as an axiom, GCH case marked open). None treats CH for arbitrary subgraphs.
