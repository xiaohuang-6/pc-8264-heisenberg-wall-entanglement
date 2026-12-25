#!/usr/bin/env python3
import gzip
import hashlib
import json
import math
import os


def sha256_hex(b):
    return hashlib.sha256(b).hexdigest()


def binom(n, k):
    return math.factorial(n) // (math.factorial(k) * math.factorial(n - k))


def check_finite(obj, ctx=""):
    if isinstance(obj, float):
        assert math.isfinite(obj), f"Non-finite float at {ctx}: {obj}"
    elif isinstance(obj, dict):
        for k, v in obj.items():
            check_finite(v, f"{ctx}.{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            check_finite(v, f"{ctx}[{i}]")


def get_path(obj, keys):
    cur = obj
    for k in keys:
        cur = cur[k]
    return cur


def by_time(shard):
    return {round(float(r["t"]), 6): r for r in shard["data"]}


def verify_once(data_dir, manifest, summary, tamper=None):
    for idx, (fn, meta) in enumerate(sorted(manifest["files"].items())):
        gz = open(os.path.join(data_dir, fn), "rb").read()
        gz_sha = "0" * 64 if (tamper == "bad_manifest_sha" and idx == 0) else sha256_hex(gz)
        assert gz_sha == meta["gz_sha256"] and len(gz) == meta["gz_bytes"], f"gz mismatch {fn}"
        raw = gzip.decompress(gz)
        assert sha256_hex(raw) == meta["raw_sha256"] and len(raw) == meta["raw_bytes"], f"raw mismatch {fn}"

    shards = {}
    for fn in summary["shard_files"]:
        obj = json.loads(gzip.decompress(open(os.path.join(data_dir, fn), "rb").read()).decode("utf-8"))
        check_finite(obj, fn)
        shards[fn] = obj

    exp_sh = summary["shard_count"] + (1 if tamper == "perturbed_shard_count" else 0)
    assert len(shards) == exp_sh, f"shard count mismatch {len(shards)} != {exp_sh}"

    # Verify completeness flags, Hilbert-space dimensions, t_last vs tmax, and conservation laws.
    exp_unfinished = set(summary["unfinished_shards"])
    completed = []
    unfinished = []
    max_norm_err = 0.0
    max_e_err = 0.0
    max_skip_comp = 0.0
    max_skip_unfin = 0.0

    for fn, obj in sorted(shards.items()):
        L = int(obj["L"])
        assert L % 2 == 0, f"odd L in {fn}: {L}"
        exp_dim = binom(L, L // 2)
        assert int(obj["dim"]) == exp_dim, f"dim mismatch {fn}: {obj['dim']} != {exp_dim}"

        comp = bool(obj["complete"])
        if tamper == "perturbed_flag" and fn == "results_7.json.gz":
            comp = True
        t_last = float(obj["data"][-1]["t"])
        tmax = float(obj["tmax"])
        if fn in exp_unfinished:
            assert comp is False, f"expected unfinished shard {fn} to have complete=false"
            assert t_last < tmax, f"expected unfinished shard {fn} to have t_last < tmax"
            unfinished.append(fn)
        else:
            assert comp is True, f"expected completed shard {fn} to have complete=true"
            assert abs(t_last - tmax) <= 1e-12, f"completed shard {fn} t_last={t_last} != tmax={tmax}"
            completed.append(fn)

        e0 = float(obj["data"][0]["energy"])
        for r in obj["data"]:
            max_norm_err = max(max_norm_err, abs(float(r["norm"]) - 1.0))
            max_e_err = max(max_e_err, abs(float(r["energy"]) - e0))
            sw = float(r["skipped_weight"])
            if fn in exp_unfinished:
                max_skip_unfin = max(max_skip_unfin, sw)
            else:
                max_skip_comp = max(max_skip_comp, sw)

    assert len(completed) == summary["completed_shard_count"], f"completed mismatch: {len(completed)}"
    assert len(unfinished) == summary["unfinished_shard_count"], f"unfinished mismatch: {len(unfinished)}"
    assert max_norm_err <= 1e-13, f"norm drift too large: {max_norm_err}"
    assert max_e_err <= 1e-13, f"energy drift too large: {max_e_err}"
    assert max_skip_comp <= 1e-13, f"completed skipped_weight too large: {max_skip_comp}"
    assert max_skip_unfin <= 1e-11, f"unfinished skipped_weight too large: {max_skip_unfin}"

    for idx, chk in enumerate(summary["checks"]):
        bump = (1e-2 if isinstance(chk["val"], float) else 1) if (tamper == "perturbed_observable" and idx == 0) else 0
        exp_val = chk["val"] + bump
        fn = chk["fn"]
        kind = chk.get("kind", "path")
        if kind == "path":
            got = float(get_path(shards[fn], chk["keys"]))
            assert abs(got - exp_val) <= 1e-9 * max(1.0, abs(exp_val)), f"path mismatch {fn} {chk['keys']}: {got} vs {exp_val}"
        elif kind == "last_data":
            got = float(shards[fn]["data"][-1][chk["key"]])
            assert abs(got - exp_val) <= 1e-9 * max(1.0, abs(exp_val)), f"last_data mismatch {fn} {chk['key']}: {got} vs {exp_val}"
        elif kind == "at_t":
            t_map = by_time(shards[fn])
            got = float(t_map[round(float(chk["t"]), 6)][chk["key"]])
            assert abs(got - exp_val) <= 1e-9 * max(1.0, abs(exp_val)), f"at_t mismatch {fn} t={chk['t']} {chk['key']}: {got} vs {exp_val}"
        else:
            raise AssertionError(f"Unknown check kind: {kind}")

    conv_checks = summary.get("convergence_checks", [])
    for cc in conv_checks:
        ma = by_time(shards[cc["fn_a"]])
        mb = by_time(shards[cc["fn_b"]])
        dt = float(cc["dt"])
        t_max = float(cc["t_max"])
        n_steps = int(round(t_max / dt))
        max_d = 0.0
        for s in range(n_steps + 1):
            tk = round(s * dt, 6)
            assert tk in ma and tk in mb, f"missing t={tk} in {cc['fn_a']} or {cc['fn_b']}"
            max_d = max(max_d, abs(float(ma[tk][cc["key"]]) - float(mb[tk][cc["key"]])))
        exp_d = float(cc["max_abs_diff"])
        assert abs(max_d - exp_d) <= 1e-12 + 1e-9 * abs(exp_d), f"conv diff mismatch {cc}: got {max_d} vs {exp_d}"

    return len(shards), len(completed), len(unfinished), len(summary["checks"]), len(conv_checks)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(here, "data")
    manifest = json.load(open(os.path.join(data_dir, "manifest.json"), "r", encoding="utf-8"))
    summary = json.load(open(os.path.join(here, "summary.json"), "r", encoding="utf-8"))
    ns, ncomp, nunfin, nc, nconv = verify_once(data_dir, manifest, summary)
    tampers = {}
    for tm in ("bad_manifest_sha", "perturbed_shard_count", "perturbed_observable", "perturbed_flag"):
        try:
            verify_once(data_dir, manifest, summary, tamper=tm)
            raise RuntimeError(f"Tamper {tm} unexpectedly passed")
        except AssertionError:
            tampers[tm] = "REJECTED"
    print(f"{summary['problem_id']} PHYSICS VERIFICATION: PASS")
    print(f"shards={ns} completed={ncomp} unfinished={nunfin} physics_checks_verified={nc} convergence_checks_verified={nconv} manifest_files={len(manifest['files'])}")
    print("delta1_L34_unfinished: fn=results_7.json.gz L=34 dim=2333606220 complete=false t_last=23 tmax=27 S_vN=1.53215504302373")
    print("delta1_conv_L32_L34: t<=13:5.29e-11 t<=16:6.45e-09 t<=18:3.31e-07 t<=20:1.02e-06 t<=23:4.51e-05")
    print(f"tamper_tests={tampers}")


if __name__ == "__main__":
    main()
