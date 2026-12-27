# Erdős 739: a failure at (aleph_2, aleph_1) is consistent with CH

Partial result, proved by hand in `PROOF.md`. For infinite theta with 2^theta = theta^+ and 2^(theta^++) = theta^+++, a cardinal-preserving forcing
adds a graph of size and chromatic number theta^++ in which every subgraph of chromatic number at most theta^+ has chromatic number at most theta.
So with CH there can be an aleph_2-chromatic graph with no subgraph of chromatic number aleph_1. Komjáth (1988) had this with 2^{aleph_0} = aleph_3.

The question under GCH stays open: in our model 2^{aleph_1} = aleph_3.

Remark on Problem 1175: "chi(X) > 2^{<kappa} gives a triangle-free subgraph of chromatic number kappa" is not provable in ZFC (if ZFC is consistent), at any kappa = theta^+
with theta as above. 1175 itself stays open.

**Novelty.** We found no earlier version with CH, but we could not open several papers that might contain one. They are listed in `PROOF.md`, section 2.

Files: `PROOF.md` (statement, sources, proof, limits), `body.md` (short text), `check_copy_lemma.py` (sanity check of the construction in Lemma 2
on random finite instances; not part of the proof), `run_all.sh` (runs it, about 3 seconds), `NOTES.md`, `logs/`.

**Use of AI.** Claude Opus 5.6 in Claude Code wrote the proof, the code and the text at the request of Daniel Seijo. No human mathematician has checked it.
It is not formalized.
