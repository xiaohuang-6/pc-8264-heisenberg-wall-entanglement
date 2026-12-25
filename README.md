# PC-8264 — Partial Computational Result

Machine-verified partial result for Physics Commons **`PC-8264`** (*Half-chain entanglement after melting a fully polarized isotropic Heisenberg wall*):

- **Archive scope:** `15` completed shards (`L=20..32`, `dim <= 601,080,390`, `t_last = tmax <= 26`) plus `1` **unfinished** shard (`data/results_7.json.gz`, `L=34`, `Delta=1`, `dim = C(34,17) = 2,333,606,220`, `complete=false`, last recorded `t=23` of target `tmax=27`).
- **Thermodynamic-limit `Delta=1` result:** `max_{t'<=t} |S_32(t') - S_34(t')| <= 4.51e-5` over integer `t in [0, 23]` (`<= 1.02e-6` for `t <= 20`, `<= 3.31e-7` for `t <= 18`, down to the `5.29e-11` `L=34` block-skipping floor for `t <= 13`). Serves as a zero-MPS-truncation short-time benchmark; does **not** extend `arXiv:1905.08756` (`L=800`, `t=400`, Sec. 7.2, Fig. 11) in size or time or determine the asymptotic `t -> infinity` scaling.
- See [`proof.md`](proof.md) for the corrected shard table, finite-size convergence analysis, full `t=0..23` series, and comparison to `arXiv:1905.08756`.
- Reproduce with `PYTHONDONTWRITEBYTECODE=1 bash verify.sh` (`check_output.txt` SHA-256 `3e1b7343ab8b6bf6f040a87996d312d0d92c524e1e700351d8414829c9765f15`, byte-identical across 2 runs, `15` complete + `1` unfinished, `22` observable checks, `11` convergence checks, `4/4` tamper tests rejected).
