"""Sanity check of the construction in Lemma 2 of PROOF.md (theta = omega) on random finite instances.
It is NOT part of the proof. Infinite sets s(x) are unions of residue classes mod M; s'(x) is given by its first N members.
build() follows the text of the lemma; verify() tests the required properties and shares no code with build()."""
import random, sys
M, N = 60, 25
def members(res):                       # increasing enumeration of {n : n mod M in res}
    n = 0
    while True:
        if n % M in res: yield n
        n += 1
def instance(rng):
    r, m = rng.randint(0, 4), rng.randint(1, 5)          # |R|, |A\R|
    R, A1 = list(range(r)), list(range(r, r + m))
    k = rng.randrange(m); al = A1[k]
    E = {(u, v) for v in range(r + m) for u in range(v) if rng.random() < .5 and not (v == al and u < r)}
    B1 = [x + 1000 for x in A1]; phi = {**{u: u for u in R}, **dict(zip(A1, B1))}
    F = {(phi[u], phi[v]) for u, v in E}
    return R, A1, B1, phi, al, phi[al], E, F
def palette(V, E, rng):                 # random palette, usually not a proper colouring
    while True:
        g = {x: rng.randrange(8) for x in V}
        s = {}
        for v in V:
            bad = {g[v]} | {g[u] for u, w in E if w == v}
            s[v] = {c for c in range(M) if c not in bad and rng.random() < .4}
        if all(s.values()): return g, s
def build(D, star, g, s, al, be, side):
    """extend (g,s) to D; side 'up': be in D is new, 'down': al in D is new"""
    G, T, used = {}, {x: [] for x in D}, set()
    gen = {x: members(s[star[x]]) for x in D}
    if side == 'up': used.add(g[al])
    else:
        e = next(c for c in range(10 * M) if c % M not in s[be] and c != g[be]); G[al] = e; used.add(e)
    def new(x):
        c = next(c for c in gen[x] if c not in used); used.add(c); return c
    for x in D:
        if x not in G: G[x] = new(x)
    for _ in range(N):
        for x in D: T[x].append(new(x))
    return G, T
def verify(D, g, s, G, T, edges):
    """properties (2), (3) for the extension on the listed edges (u<v), and the conditions on single vertices"""
    col = lambda x: G[x] if x in G else g[x]
    inres = lambda c, v: (c in T[v]) if v in T else (c % M in s[v])
    for x in D:
        if G[x] in T[x] or len(set(T[x])) < N: return False
    for u, v in edges:
        if u in D or v in D:
            if inres(col(u), v) or col(u) == col(v): return False
    return True
def main(seed=1175, trials=20000):
    rng = random.Random(seed); caught = 0; tried = 0
    for _ in range(trials):
        R, A1, B1, phi, al, be, E, F = instance(rng); inv = {b: a for a, b in phi.items()}
        edges = E | F | {(al, be)}
        for side in ('up', 'down'):
            V, E0, D, star = (R + A1, E, B1, inv) if side == 'up' else (R + B1, F, A1, phi)
            g, s = palette(V, E0, rng)
            G, T = build(D, star, g, s, al, be, side)
            if not verify(D, g, s, G, T, edges): print('FAIL', side, R, A1, E, g, s); return 1
            # control that must be rejected: give the new end of the edge {al,be} the colour of its other end
            bad = dict(G)
            if side == 'up': bad[be] = g[al]
            else: bad[al] = g[be]
            tried += 1; caught += not verify(D, g, s, bad, T, edges)
    print(f'accepted {2*trials} extensions; rejected {caught} of {tried} corrupted ones')
    return 0 if caught == tried else 1
sys.exit(main())
