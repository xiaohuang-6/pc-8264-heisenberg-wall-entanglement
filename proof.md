# PC-8264: Exact half-chain entanglement evolution of melting XXZ/Heisenberg domain walls across `L=20..32` (`dim` up to `max=2333606220`): final `S_vN(t_max) in [1.2249, 1.5881]`

Machine-verified **partial computational result** for Physics Commons problem **`PC-8264`** (*Half-chain entanglement after melting a fully polarized isotropic Heisenberg wall*).

> **Honest scope boundary:** Finite-size, finite-time (`L <= 32`, `t_max <= 26`) exact Krylov/statevector evolution; does **not** prove the asymptotic `t -> infinity` scaling of `S_vN(t)`.

## 1. Key Physics Summary

- **Headline result:** Exact half-chain entanglement evolution of melting XXZ/Heisenberg domain walls across `L=20..32` (`dim` up to `max=2333606220`): final `S_vN(t_max) in [1.2249, 1.5881]`
- **Shards archived:** `16` completed non-smoke shard(s) (`data/results*.json.gz`), zero NaN/Inf values.
- **Source code:** `data/solve.cpp.gz` (lossless `gzip -9 -n`).

## 2. Reproducible Observable Table

| Shard | `L` | `Δ` | `dim` | `t_max` | `S_vN(t_max)` | `S_2(t_max)` | `S_num(t_max)` | `n_mean(t_max)` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `results_0.json.gz` | 20 | 1.0000 | 184756 | 16 | 1.39758 | 1.20304 | 1.31450 | 1.98479 |
| `results_1.json.gz` | 22 | 1.0000 | 705432 | 17.5 | 1.42415 | 1.22314 | 1.32887 | 2.09700 |
| `results_10.json.gz` | 32 | 0.8090 | 601080390 | 26 | 1.46630 | 1.22957 | 1.35618 | 4.40024 |
| `results_11.json.gz` | 32 | 0.8660 | 601080390 | 26 | 1.50994 | 1.28839 | 1.40060 | 3.95226 |
| `results_12.json.gz` | 32 | 0.9239 | 601080390 | 26 | 1.55021 | 1.33898 | 1.43930 | 3.44497 |
| `results_13.json.gz` | 32 | 0.9659 | 601080390 | 26 | 1.57442 | 1.35551 | 1.46120 | 3.04216 |
| `results_14.json.gz` | 32 | 0.9877 | 601080390 | 26 | 1.58459 | 1.36418 | 1.46954 | 2.82172 |
| `results_15.json.gz` | 32 | 0.9969 | 601080390 | 26 | 1.58809 | 1.36736 | 1.47208 | 2.72578 |
| `results_2.json.gz` | 24 | 1.0000 | 2704156 | 19 | 1.46855 | 1.26127 | 1.36660 | 2.19766 |
| `results_3.json.gz` | 26 | 1.0000 | 10400600 | 21 | 1.48668 | 1.26556 | 1.38041 | 2.35430 |
| `results_4.json.gz` | 28 | 1.0000 | 40116600 | 22.5 | 1.52779 | 1.31812 | 1.42251 | 2.46177 |
| `results_5.json.gz` | 30 | 1.0000 | 155117520 | 24 | 1.55015 | 1.33439 | 1.43646 | 2.55591 |
| `results_6.json.gz` | 32 | 1.0000 | 601080390 | 25.5 | 1.58556 | 1.36726 | 1.46935 | 2.65432 |
| `results_7.json.gz` | 34 | 1.0000 | 2333606220 | 27 | 1.53216 | 1.32303 | 1.42544 | 2.49963 |
| `results_8.json.gz` | 32 | 0.5000 | 601080390 | 26 | 1.22490 | 0.99499 | 1.11491 | 6.27151 |
| `results_9.json.gz` | 32 | 0.7071 | 601080390 | 26 | 1.46653 | 1.27325 | 1.35104 | 5.10581 |

## 3. Verification

Pure Python 3 standard library only (zero external dependencies):

```bash
PYTHONDONTWRITEBYTECODE=1 bash verify.sh
```

- Verified byte-identical across 2 consecutive runs (`check_output.txt` SHA-256 `ab28500ee6fe8561087bedc4078d73f94606c729c343df6f4133ffe7325c64dc`).
- Rejects `4/4` fail-closed tamper tests (`bad_manifest_sha`, `perturbed_shard_count`, `perturbed_observable`, `perturbed_flag`).
