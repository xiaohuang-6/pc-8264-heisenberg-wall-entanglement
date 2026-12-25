# PC-8264: Exact XXZ/Heisenberg domain-wall entanglement evolution (`L=20..32` complete, `L=34` unfinished to `t=23`)

Machine-verified **partial computational result** for Physics Commons problem **`PC-8264`** (*Half-chain entanglement after melting a fully polarized isotropic Heisenberg wall*):

$$H = -J \sum_{j=0}^{L-2}\left[S_j^x S_{j+1}^x + S_j^y S_{j+1}^y + \Delta\left(S_j^z S_{j+1}^z - \tfrac{1}{4}\right)\right], \qquad J = 1,\ \hbar = 1,$$

initialized in the domain wall $|\uparrow\rangle^{\otimes L/2} \otimes |\downarrow\rangle^{\otimes L/2}$ on an open chain of even length $L$, evolved in the $S_{\mathrm{tot}}^z = 0$ sector of Hilbert-space dimension $\dim = \binom{L}{L/2}$.

> **Honest scope boundary:** `15` completed shards covering $L \in \{20, 22, 24, 26, 28, 30, 32\}$ ($\dim \le 601{,}080{,}390$, $t_{\mathrm{last}} = t_{\max} \le 26$) plus `1` **unfinished** shard (`results_7.json.gz`, $L = 34$, $\Delta = 1$, $\dim = \binom{34}{17} = 2{,}333{,}606{,}220$, `complete=false`, last recorded $t = 23$ of target $t_{\max} = 27$). At $\Delta = 1$, the thermodynamic-limit half-chain entanglement $S(t)$ is converged with $\max_{t' \le t}|S_{32}(t') - S_{34}(t')| \le 4.51 \times 10^{-5}$ over integer $t \in [0, 23]$ (and $\le 1.02 \times 10^{-6}$ for $t \le 20$, $\le 3.31 \times 10^{-7}$ for $t \le 18$, down to a $5.29 \times 10^{-11}$ block-skipping floor for $t \le 13$). This archive does **not** extend the $L = 800, t = 400$ tDMRG data of `arXiv:1905.08756` (Sec. 7.2, Fig. 11) in system size or time and does **not** determine the asymptotic $t \to \infty$ scaling of $S(t)$.

## 1. Key Physics & Archive Summary

- **Archived shards:** `16` non-smoke shards (`data/results_*.json.gz`): **`15` completed** (`complete=true`, $t_{\mathrm{last}} = t_{\max}$) and **`1` unfinished** (`results_7.json.gz`, $L = 34$, $\Delta = 1$, `complete=false`, last record at $t = 23$ out of target $t_{\max} = 27$). Zero NaN/Inf values.
- **Dimensions verified:** $\dim = \binom{L}{L/2}$ for every shard (up to $601{,}080{,}390$ for completed $L = 32$ runs and $2{,}333{,}606{,}220$ for unfinished $L = 34$).
- **Last-record $S_{\mathrm{vN}}(t_{\mathrm{last}})$ range:** $[1.224901,\, 1.588086]$ across both the 15 completed shards and all 16 archived shards (`1.224901` at $L=32, \Delta=0.5, t=26$; `1.588086` at $L=32, \Delta=\cos(\pi/40), t=26$). **Note:** the tabulated final-time rows are affected by reflections from the open chain ends; use Section 3 for the infinite-length-converged $\Delta = 1$ curve $S(t)$.
- **Numerical method & conservation (`data/solve.cpp.gz`):** Exact real-time Chebyshev expansion of the full statevector in Schmidt-block form $\psi_n[a][b]$ ($n$ spins transferred across the central bond), with exact entanglement spectra via LAPACK `zherk` + `zheev`. Across all 16 shards: $\max|\mathrm{norm} - 1| = 6.99 \times 10^{-14}$ and $\max|E - E_0| = 4.80 \times 10^{-14}$. Completed shards ($L \le 32$) have $\max \mathrm{skipped\_weight} = 2.60 \times 10^{-14}$ (entropy-skip bound $w(\ln d - \ln w) \le 8.38 \times 10^{-13}$, consistent with default `skip_tol = 1e-12`). Unfinished `results_7.json.gz` ($L = 34$) has $\max \mathrm{skipped\_weight} = 2.35 \times 10^{-12}$ (entropy-skip bound $\le 8.62 \times 10^{-11}$, consistent with `skip_tol = 1e-10`), producing the $\sim 10^{-12}\text{–}5.3 \times 10^{-11}$ baseline floor in $|S_{32}(t) - S_{34}(t)|$ at $t \in \{1, 3, 6, 9, 13\}$.

## 2. Reproducible Shard Table (Last Recorded Time)

Values below are reported at each shard's true **last recorded time `t_last`** (not `t_target` for the unfinished $L = 34$ shard). All $\Delta < 1$ shards sit at $\Delta = \cos(\pi/m)$ ($m = 3, 4, 5, 6, 8, 12, 20, 40$; $|\Delta - \cos(\pi/m)| = 0$ in IEEE-754 double precision).

| Shard | Status | `L` | `Δ` | `dim = C(L,L/2)` | `t_target` | `t_last` | `dt_out` | `S_vN(t_last)` | `S_2(t_last)` | `S_num(t_last)` | `n_mean(t_last)` | `max\|norm-1\|` | `max\|dE\|` | `max skip` |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `results_0.json.gz` | complete | 20 | 1.0000 | 184756 | 16 | 16 | 0.25 | 1.39758 | 1.20304 | 1.31450 | 1.98479 | 1.0e-14 | 4.0e-15 | 2.3e-14 |
| `results_1.json.gz` | complete | 22 | 1.0000 | 705432 | 17.5 | 17.5 | 0.25 | 1.42415 | 1.22314 | 1.32887 | 2.09700 | 2.5e-14 | 1.2e-14 | 2.3e-14 |
| `results_2.json.gz` | complete | 24 | 1.0000 | 2704156 | 19 | 19 | 0.25 | 1.46855 | 1.26127 | 1.36660 | 2.19766 | 3.0e-15 | 3.0e-15 | 2.5e-14 |
| `results_3.json.gz` | complete | 26 | 1.0000 | 10400600 | 21 | 21 | 0.25 | 1.48668 | 1.26556 | 1.38041 | 2.35430 | 2.6e-14 | 1.3e-14 | 2.6e-14 |
| `results_4.json.gz` | complete | 28 | 1.0000 | 40116600 | 22.5 | 22.5 | 0.25 | 1.52779 | 1.31812 | 1.42251 | 2.46177 | 5.0e-14 | 2.7e-14 | 2.3e-14 |
| `results_5.json.gz` | complete | 30 | 1.0000 | 155117520 | 24 | 24 | 0.5 | 1.55015 | 1.33439 | 1.43646 | 2.55591 | 7.0e-14 | 4.8e-14 | 1.1e-14 |
| `results_6.json.gz` | complete | 32 | 1.0000 | 601080390 | 25.5 | 25.5 | 0.5 | 1.58556 | 1.36726 | 1.46935 | 2.65432 | 3.0e-14 | 1.0e-14 | 1.0e-14 |
| `results_7.json.gz` | **unfinished** (`complete=false`) | 34 | 1.0000 | 2333606220 | 27 | **23** | 1 | **1.53216** | **1.32303** | **1.42544** | **2.49963** | 2.0e-14 | 1.0e-14 | 2.4e-12 |
| `results_8.json.gz` | complete | 32 | 0.5000 (`cos(pi/3)`) | 601080390 | 26 | 26 | 0.5 | 1.22490 | 0.99499 | 1.11491 | 6.27151 | 0.0e+00 | 5.0e-15 | 1.5e-14 |
| `results_9.json.gz` | complete | 32 | 0.7071 (`cos(pi/4)`) | 601080390 | 26 | 26 | 0.5 | 1.46653 | 1.27325 | 1.35104 | 5.10581 | 2.0e-14 | 4.0e-15 | 2.3e-14 |
| `results_10.json.gz` | complete | 32 | 0.8090 (`cos(pi/5)`) | 601080390 | 26 | 26 | 0.5 | 1.46630 | 1.22957 | 1.35618 | 4.40024 | 3.0e-14 | 1.4e-14 | 2.4e-14 |
| `results_11.json.gz` | complete | 32 | 0.8660 (`cos(pi/6)`) | 601080390 | 26 | 26 | 0.5 | 1.50994 | 1.28839 | 1.40060 | 3.95226 | 1.0e-15 | 7.0e-15 | 1.5e-14 |
| `results_12.json.gz` | complete | 32 | 0.9239 (`cos(pi/8)`) | 601080390 | 26 | 26 | 0.5 | 1.55021 | 1.33898 | 1.43930 | 3.44497 | 2.0e-15 | 4.0e-15 | 2.4e-14 |
| `results_13.json.gz` | complete | 32 | 0.9659 (`cos(pi/12)`) | 601080390 | 26 | 26 | 0.5 | 1.57442 | 1.35551 | 1.46120 | 3.04216 | 3.0e-14 | 6.0e-15 | 1.8e-14 |
| `results_14.json.gz` | complete | 32 | 0.9877 (`cos(pi/20)`) | 601080390 | 26 | 26 | 0.5 | 1.58459 | 1.36418 | 1.46954 | 2.82172 | 3.0e-14 | 1.0e-14 | 1.5e-14 |
| `results_15.json.gz` | complete | 32 | 0.9969 (`cos(pi/40)`) | 601080390 | 26 | 26 | 0.5 | 1.58809 | 1.36736 | 1.47208 | 2.72578 | 3.0e-14 | 1.3e-14 | 1.1e-14 |

## 3. Infinite-Length Limit `S(t)` at `Δ = 1`: Finite-Size Convergence & Error Estimates

### 3.1 Boundary Contamination of Tabulated Final-Time Values

For a single magnon emitted from the central bond into the polarized background, $\varepsilon(k) = J(\Delta - \cos k)$ has maximum group velocity $v_{\max} = J = 1$. The round-trip distance from the central bond to an open end ($h - 1 = L/2 - 1$ bonds) and back is $2(h - 1) = L - 2$. Because of the Bessel/Airy leading edge ahead of $x = t$, boundary reflections contaminate $S_L(t_{\mathrm{last}})$ at the $10^{-3}$ level whenever $(L - 2) - t \lesssim 4$:

| `L` | `t_last` | `S_L(t_last)` | Reference (`L_ref`) | `S_L(t_last) - S_{L_ref}(t_last)` |
|---:|---:|---:|---:|---:|
| 20 | 16 | 1.39758481 | 1.39330595 (`L=34`) | `+4.279e-03` |
| 22 | 17.5 | 1.42415481 | 1.42215664 (`L=32`) | `+1.998e-03` |
| 24 | 19 | 1.46854721 | 1.47124859 (`L=34`) | `-2.701e-03` |
| 26 | 21 | 1.48668403 | 1.48877727 (`L=34`) | `-2.093e-03` |
| 28 | 22.5 | 1.52779263 | 1.52648886 (`L=32`) | `+1.304e-03` |
| 30 | 24 | 1.55014547 | 1.54849845 (`L=32`) | `+1.647e-03` |
| 32 | 25.5 | 1.58555895 | — (unbracketed) | est. `~6e-4–1.1e-3` from `(L-2)-t = 4.5` scaling |

For the `t = 16` example explicitly noted in review, the finite-size sequence converges super-exponentially with alternating sign:

| `L` | 20 | 22 | 24 | 26 | 28 | 30 | 32 | 34 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `S_vN(16)` | 1.39758481 | 1.39251385 | 1.39341581 | 1.39329358 | 1.39330710 | 1.39330586 | 1.39330596 | 1.39330595 |
| `S_L(16) - S_32(16)` | `+4.28e-03` | `-7.92e-04` | `+1.10e-04` | `-1.24e-05` | `+1.15e-06` | `-9.65e-08` | `0` | `-6.45e-09` |

Consecutive differences $|S_L(t) - S_{L+2}(t)|$ decay with a ratio $|S_{L-2} - S_L| / |S_L - S_{L+2}|$ that grows with $L$: at $t = 16$ it rises from `5.62` ($L=22$) to `14.96` ($L=32$); at $t = 22$ it is `6.53` ($L=32$); at $t = 23$ it is `7.20` ($L=32$).

### 3.2 Converged Time Windows `t_conv(ε)` at `Δ = 1`

Because $S_L(t) - S_{L+2}(t)$ oscillates with period $\approx 3$ and crosses zero near $t \approx 14, 17, 20, 23$ (for example $|S_{32}(23) - S_{34}(23)| = 5.69 \times 10^{-6}$ is smaller than $|S_{32}(22) - S_{34}(22)| = 4.51 \times 10^{-5}$), we define the convergence window using the **cumulative maximum** $\max_{t' \le t} |S_L(t') - S_{L+2}(t')|$:

| Tolerance `ε` | Max integer `t` with `max_{t'≤t} \|S_32 − S_34\| ≤ ε` | Next integer `t` error | Max half-integer `t` with `max_{t'≤t} \|S_30 − S_32\| ≤ ε` | Next `Δt=0.5` error |
|---:|---:|---:|---:|---:|
| `1e-10` | `13` | `1.16e-10` (`t=14`) | `12.0` | `1.53e-10` (`t=12.5`) |
| `1e-09` | `14` | `1.82e-09` (`t=15`) | `13.5` | `2.02e-09` (`t=14.0`) |
| `1e-08` | `16` | `3.44e-08` (`t=17`) | `14.5` | `2.91e-08` (`t=15.0`) |
| `1e-07` | `17` | `3.31e-07` (`t=18`) | `16.5` | `3.70e-07` (`t=17.0`) |
| `1e-06` | `18` | `1.02e-06` (`t=19`) | `17.0` | `1.42e-06` (`t=17.5`) |
| `1e-05` | `20` | `1.46e-05` (`t=21`) | `18.5` | `1.00e-05` (`t=19.0`) |
| `1e-04` | `23` (end of `L=34`) | — | `20.5` | `1.00e-04` (`t=21.0`) |
| `1e-03` | `23` (end of `L=34`) | — | `23.5` | `1.65e-03` (`t=24.0`) |

- For `t <= 13`, $|S_{32}(t) - S_{34}(t)| \le 5.29 \times 10^{-11}$ is dominated by the `L=34` block-skipping floor ($\le 8.62 \times 10^{-11}$); finite-size differences dominate for $t \ge 14$.
- For `t in [0, 23]` (integer grid), the conservative bracket on $|S_{34}(t) - S_\infty(t)|$ is $\le \max_{t' \le t}|S_{32}(t') - S_{34}(t')| \le 4.51 \times 10^{-5}$ (at $t = 22$, where the geometric-tail estimate is $\approx 8.2 \times 10^{-6}$ using decay ratio $6.53$; at $t = 23$, $|S_{32} - S_{34}| = 5.69 \times 10^{-6}$ and tail estimate $\approx 9.2 \times 10^{-7}$).
- The remaining `L = 32` records at `t = 24, 24.5, 25, 25.5` are **not** bracketed by `L = 34`; by matching margin $(L - 2) - t \in [4.5, 6]$ against `L = 24..30`, the finite-size error on `L = 32` is estimated at $\sim 2 \times 10^{-5}\text{–}3 \times 10^{-4}$ ($t=24$), $\sim 10^{-4}\text{–}6 \times 10^{-4}$ ($t=25$), and $\sim 6 \times 10^{-4}\text{–}1.1 \times 10^{-3}$ ($t=25.5$).
- On the `Δ < 1` anisotropy scan (`results_8..15.json.gz`), only `L = 32` is archived, so direct $|S_{32} - S_{30}|$ bracketing is not available; however, the boundary magnetization $0.5 - \langle S_0^z(t) \rangle$ arrives at the same times across all $\Delta \in [0.5, 1.0]$ (crossing $10^{-6}$ at $t = 10$, $10^{-4}$ at $t = 12$, and $10^{-2}$ at $t = 14.5\text{–}15$), consistent with the $\Delta$-independent single-magnon velocity $v_{\max} = J = 1$.

### 3.3 Converged `Δ = 1` Integer-Time Series (`L = 34`, `t = 0..23`)

| `t` | `S_vN(t)` (`L=34`) | `\|S_32 − S_34\|` | `max_{t'≤t}\|S_32 − S_34\|` | `\|S_30 − S_32\|` | `S_2(t)` | `S_num(t)` | `n_mean(t)` | `n_var(t)` | `0.5 − ⟨S_0^z(t)⟩` |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0.00000000 | 0.00e+00 | 0.00e+00 | 0.00e+00 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.00e+00 |
| 1 | 0.50702584 | 1.30e-12 | 1.30e-12 | 2.00e-15 | 0.392958 | 0.506275 | 0.204133 | 0.162507 | 0.00e+00 |
| 2 | 0.72759868 | 4.00e-15 | 1.30e-12 | 9.99e-16 | 0.702317 | 0.711779 | 0.481571 | 0.256205 | 0.00e+00 |
| 3 | 0.84469968 | 3.16e-12 | 3.16e-12 | 2.00e-15 | 0.756519 | 0.809031 | 0.616001 | 0.304430 | 0.00e+00 |
| 4 | 0.94402760 | 2.00e-15 | 3.16e-12 | 0.00e+00 | 0.814428 | 0.914798 | 0.782866 | 0.374330 | 0.00e+00 |
| 5 | 0.96127148 | 2.00e-15 | 3.16e-12 | 3.00e-15 | 0.777818 | 0.924287 | 0.936003 | 0.375197 | 0.00e+00 |
| 6 | 1.02030401 | 5.27e-11 | 5.27e-11 | 9.99e-15 | 0.820904 | 0.972969 | 1.019037 | 0.414258 | 0.00e+00 |
| 7 | 1.09988191 | 0.00e+00 | 5.27e-11 | 0.00e+00 | 0.932046 | 1.054259 | 1.144355 | 0.488065 | 1.00e-11 |
| 8 | 1.11725393 | 0.00e+00 | 5.27e-11 | 9.99e-15 | 0.951634 | 1.069922 | 1.276106 | 0.501334 | 3.50e-10 |
| 9 | 1.16041787 | 2.49e-11 | 5.27e-11 | 2.00e-14 | 0.976979 | 1.104890 | 1.359655 | 0.539257 | 1.15e-08 |
| 10 | 1.21631092 | 0.00e+00 | 5.27e-11 | 7.99e-14 | 1.041339 | 1.161695 | 1.467643 | 0.608128 | 2.29e-07 |
| 11 | 1.24205717 | 1.70e-13 | 5.27e-11 | 5.25e-12 | 1.064933 | 1.180091 | 1.575568 | 0.627462 | 3.02e-06 |
| 12 | 1.28260688 | 3.50e-13 | 5.27e-11 | 6.42e-11 | 1.091422 | 1.207643 | 1.640458 | 0.664005 | 2.77e-05 |
| 13 | 1.32730308 | 5.29e-11 | 5.29e-11 | 2.56e-10 | 1.136694 | 1.250924 | 1.729448 | 0.723299 | 1.85e-04 |
| 14 | 1.33729895 | 1.16e-10 | 1.16e-10 | 2.02e-09 | 1.137592 | 1.257985 | 1.832010 | 0.730526 | 9.16e-04 |
| 15 | 1.35518630 | 1.82e-09 | 1.82e-09 | 2.91e-08 | 1.146921 | 1.270501 | 1.899656 | 0.752812 | 3.45e-03 |
| 16 | 1.39330595 | 6.45e-09 | 6.45e-09 | 9.65e-08 | 1.195892 | 1.308409 | 1.980584 | 0.814041 | 9.94e-03 |
| 17 | 1.41258437 | 3.44e-08 | 3.44e-08 | 3.70e-07 | 1.217643 | 1.323375 | 2.072225 | 0.835665 | 2.19e-02 |
| 18 | 1.43730543 | 3.31e-07 | 3.31e-07 | 3.44e-06 | 1.232998 | 1.338094 | 2.130283 | 0.861490 | 3.67e-02 |
| 19 | 1.47124859 | 1.02e-06 | 1.02e-06 | 1.00e-05 | 1.265098 | 1.369937 | 2.198936 | 0.917698 | 4.55e-02 |
| 20 | 1.48103174 | 2.51e-07 | 1.02e-06 | 1.00e-06 | 1.268826 | 1.378445 | 2.287741 | 0.929959 | 4.02e-02 |
| 21 | 1.48877727 | 1.46e-05 | 1.46e-05 | 1.00e-04 | 1.267569 | 1.382737 | 2.350527 | 0.940732 | 2.64e-02 |
| 22 | 1.51637929 | 4.51e-05 | 4.51e-05 | 2.95e-04 | 1.300396 | 1.409835 | 2.416272 | 0.996932 | 2.18e-02 |
| 23 | 1.53215504 | 5.69e-06 | 4.51e-05 | 4.10e-05 | 1.323028 | 1.425441 | 2.499629 | 1.025850 | 3.36e-02 |

### 3.4 Short-Time Scaling Behavior (`t <= 23`)

Over the converged window $t \in [0, 23]$, $S(t)$ shows pronounced period-$\approx 3$ oscillations: unit-step logarithmic slopes $\Delta S / \Delta \ln t$ vary between `0.1349` (`[13, 14]`) and `0.6278` (`[18, 19]`), while 3-unit smoothed slopes $(S(t+3) - S(t)) / \ln((t+3)/t)$ fluctuate between `0.3078` and `0.4535` for $t \in [5, 20]$. Simple two-parameter fits on the converged data give:

- `t in [4, 23]`: $S \approx 0.3903 + 0.3612 \ln t$ ($\mathrm{RMSE} = 0.0167$) vs log-log OLS power law $S \approx 0.6123\, t^{0.2948}$ ($\mathrm{RMSE} = 0.0124$).
- `t in [8, 23]`: $S \approx 0.3087 + 0.3907 \ln t$ ($\mathrm{RMSE} = 0.0071$) vs $S \approx 0.6134\, t^{0.2943}$ ($\mathrm{RMSE} = 0.0098$).
- `t in [10, 23]`: $S \approx 0.3293 + 0.3835 \ln t$ ($\mathrm{RMSE} = 0.0070$) vs $S \approx 0.6405\, t^{0.2792}$ ($\mathrm{RMSE} = 0.0075$).
- Fixing the semiclassical slope $0.5 \ln t + c$ over `t in [8, 23]` gives $c = 0.0144$ with a substantially larger $\mathrm{RMSE} = 0.0355$ (for `t in [10, 23]`: $c = 0.0065$, $\mathrm{RMSE} = 0.0306$).

Thus, the converged $t \le 23$ window cannot distinguish a logarithm from a small power law and lies far earlier than the asymptotic regime.

## 4. What This Adds Beyond `arXiv:1905.08756` (Sec. 7.2, Fig. 11)

Grégoire Misguich, Nicolas Pavloff, and Vincent Pasquier (*Domain wall problem in the quantum XXZ chain and semiclassical behavior close to the isotropic point*, SciPost Phys. **7**, 025 (2019), `arXiv:1905.08756`, Sec. 7.2 and Fig. 11) already reported tDMRG data for $S(t)$ at $\Delta = 1$ on $L = 800$ sites up to $t = 400$, finding growth compatible with a logarithmic law (with a prefactor above the naive semiclassical $\tfrac{1}{2}\ln t$ estimate) while leaving the asymptotic $t \to \infty$ law unsettled.

- **What this submission does *not* do:** It does not reach larger $L$ ($L \le 34$ vs $L = 800$), does not reach longer $t$ (converged $t \le 23$ vs $t = 400$), and does not resolve whether $S(t)$ is asymptotically logarithmic or a small power law.
- **What this submission *does* add:**
  1. An **independent, zero-MPS-truncation / zero-Trotter-error** full-statevector reference curve for $S(t)$ over $t \in [0, 23]$ at $\Delta = 1$, with machine-precision norm and energy conservation ($\le 7.0 \times 10^{-14}$ and $\le 4.8 \times 10^{-14}$), explicit Schmidt-block skip bounds ($\le 8.4 \times 10^{-13}$ for $L \le 32$, $\le 8.6 \times 10^{-11}$ for $L = 34$), and directly measured finite-size error brackets across $L = 20, 22, \dots, 34$ ($\dim$ up to $2{,}333{,}606{,}220$).
  2. Co-archived **exact entanglement and transport diagnostics** at every output time on the same states: Rényi-2 entropy $S_2(t)$, number entropy $S_{\mathrm{num}}(t)$, transferred-spin moments $\langle n(t) \rangle$ and $\mathrm{Var}[n(t)]$, full sector-weight distribution $p_n(t)$, top 24 Schmidt eigenvalues, and full site-resolved magnetization profiles $\langle S_j^z(t) \rangle$ (which also expose the boundary-arrival timescale directly).
  3. A completed $L = 32$ **anisotropy scan** at exact $\Delta = \cos(\pi/m)$ ($m = 3, 4, 5, 6, 8, 12, 20, 40$, plus $\Delta = 1$) up to $t = 26$ ($25.5$ at $\Delta = 1$) for short-time benchmarking of the crossover toward the isotropic point.

## 5. Verification

Pure Python 3 standard library only (zero external dependencies):

```bash
PYTHONDONTWRITEBYTECODE=1 bash verify.sh
```

- Verified byte-identical across 2 consecutive runs (`check_output.txt` SHA-256 `3e1b7343ab8b6bf6f040a87996d312d0d92c524e1e700351d8414829c9765f15`).
- Verifies all `18` archived file SHA-256 digests (`data/manifest.json`), `dim = C(L, L/2)` and `complete` flags (`15` complete, `1` unfinished `results_7.json.gz`), conservation laws, `22` exact observable/metadata checks, `11` finite-size convergence-bound checks, and rejects `4/4` fail-closed tamper tests (`bad_manifest_sha`, `perturbed_shard_count`, `perturbed_observable`, `perturbed_flag`).
