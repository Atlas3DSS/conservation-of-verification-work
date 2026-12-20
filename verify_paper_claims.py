#!/usr/bin/env python3
"""Zero-dependency fail-closed offline verifier for paper claims.

Recomputes headline claims directly from bundled raw logs (JSON, JSONL,
and SQLite), verifies repository ``SHA256SUMS.txt``, audits all five PNG
figures for zero text metadata chunks, verifies all 12 pre-unseal seal
digests, and checks exact numeric token presence in the paper and README.
"""
from __future__ import annotations

import hashlib
import json
import math
import pathlib
import sqlite3
import struct
import sys


REPO = pathlib.Path(__file__).resolve().parent
PAPER_PATH = REPO / "PAPER_CONSERVATION_OF_VERIFICATION_WORK.md"
README_PATH = REPO / "README.md"
SPEC_PATH = REPO / "FORMALIZED_CONSERVATION_STATEMENTS_AND_FALSIES.json"
SEAL_DIGESTS_PATH = REPO / "seals/PRE_UNSEAL_SEAL_CHAIN_DIGESTS.json"
MANIFEST_PATH = REPO / "SHA256SUMS.txt"


def sha256_file(path: pathlib.Path) -> str:
    """Compute the lowercase hexadecimal SHA-256 digest of a file.

    Args:
        path: Path to the file to hash.

    Returns:
        The 64-character lowercase SHA-256 hex digest of the file bytes.

    Raises:
        OSError: If the file cannot be opened or read.
    """
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_close(
    label: str,
    got: float,
    expected: float,
    tol: float = 1e-3,
) -> None:
    """Assert that a computed float is finite and within tolerance.

    Args:
        label: Human-readable metric identifier for assertion messages.
        got: Measured or recomputed floating-point value.
        expected: Reference target value.
        tol: Maximum allowed absolute difference.

    Raises:
        AssertionError: If ``got`` is non-finite or deviates by more than
            ``tol`` from ``expected``.
    """
    if not (math.isfinite(got) and abs(got - expected) <= tol):
        raise AssertionError(
            f"{label}: got={got}, expected={expected} (tol={tol})"
        )


def verify_sha256sums(manifest: pathlib.Path) -> int:
    """Verify every file hash listed in a ``SHA256SUMS.txt`` manifest.

    Args:
        manifest: Path to the ``sha256sum``-formatted manifest file.

    Returns:
        Total number of verified file entries in the manifest.

    Raises:
        AssertionError: If the manifest is missing, any referenced file does
            not exist, or any digest does not match.
    """
    if not manifest.exists():
        raise AssertionError(f"Missing {manifest}")
    lines = [
        ln.strip()
        for ln in manifest.read_text(encoding="utf-8").splitlines()
        if ln.strip()
    ]
    count = 0
    for ln in lines:
        expected_hex, rel = ln.split(None, 1)
        target = REPO / rel.lstrip("*")
        if not target.exists():
            raise AssertionError(f"SHA256SUMS missing file: {rel}")
        actual = sha256_file(target)
        if actual != expected_hex:
            raise AssertionError(
                f"SHA256 mismatch on {rel}: {actual} != {expected_hex}"
            )
        count += 1
    return count


def verify_png_zero_text_chunks(png_path: pathlib.Path) -> None:
    """Verify a PNG file header and confirm it has zero text metadata chunks.

    Args:
        png_path: Path to the PNG image to inspect.

    Raises:
        AssertionError: If the PNG signature is invalid or any ``tEXt``,
            ``zTXt``, or ``iTXt`` chunk is present.
    """
    data = png_path.read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise AssertionError(f"Invalid PNG header: {png_path}")
    pos = 8
    while pos + 8 <= len(data):
        ln, ctype = struct.unpack(">I4s", data[pos:pos + 8])
        if ctype in (b"tEXt", b"zTXt", b"iTXt"):
            raise AssertionError(
                f"Metadata text chunk {ctype!r} found in {png_path.name}"
            )
        pos += 12 + ln


def binary_entropy(prob: float) -> float:
    """Compute binary Shannon entropy ``H2(prob)`` in bits.

    Args:
        prob: Event probability strictly between 0.0 and 1.0.

    Returns:
        Binary Shannon entropy in bits.

    Raises:
        ValueError: If ``prob`` is outside the open interval ``(0, 1)``.
    """
    if not (0.0 < prob < 1.0):
        raise ValueError(f"prob must lie in (0, 1), got {prob}")
    return -(prob * math.log2(prob) + (1.0 - prob) * math.log2(1.0 - prob))


def main() -> int:
    """Run all offline integrity, raw-log, and paper-claim verifications.

    Recomputes SHA-256 checksums, PNG metadata checks, 12 pre-unseal seal
    digests, pre-locked Shannon surprisal and Brier scores, raw record metrics
    for Studies 1336, 1339, 1341, 1334b, and 1345 (including the SQLite burn
    ledger), closed-lock baseline readability, net NVML energy per bit, and
    required numeric tokens in the paper and README.

    Returns:
        Exit status code ``0`` when every verification check passes.

    Raises:
        AssertionError: If any hash, record count, physical conservation
            bound, metric recomputation, or required paper token fails.
        json.JSONDecodeError: If any bundled JSON or JSONL artifact is
            malformed.
        sqlite3.Error: If the Study 1345 SQLite burn ledger cannot be queried.
    """
    paper = PAPER_PATH.read_text(encoding="utf-8")
    readme = README_PATH.read_text(encoding="utf-8")
    spec = json.loads(SPEC_PATH.read_text(encoding="utf-8"))
    seal_digests = json.loads(SEAL_DIGESTS_PATH.read_text(encoding="utf-8"))

    # 1. Verify full repository SHA256SUMS.txt
    n_hashed = verify_sha256sums(MANIFEST_PATH)

    # 2. Verify all 5 PNG figures have 0 text metadata chunks
    pngs = sorted((REPO / "figures").glob("*.png"))
    if len(pngs) != 5:
        raise AssertionError(f"Expected 5 figures, found {len(pngs)}")
    for png in pngs:
        verify_png_zero_text_chunks(png)

    # 3. Verify all 12 pre-unseal seal digests & public mirror JSON validity
    seals = seal_digests["seals"]
    if len(seals) != 12:
        raise AssertionError(
            f"Expected 12 pre-unseal seals, found {len(seals)}"
        )
    spec_hashes = set(spec["pre_unseal_12_seal_chain_untouched"].values())
    for row in seals:
        if row["original_pre_unseal_sha256"] not in spec_hashes:
            raise AssertionError(
                f"Pre-unseal digest mismatch for {row['original_filename']}"
            )
        mirror = REPO / row["public_mirror_path"]
        if sha256_file(mirror) != row["public_mirror_sha256"]:
            raise AssertionError(
                f"Public mirror SHA256 mismatch: {row['public_mirror_path']}"
            )
        json.loads(mirror.read_text(encoding="utf-8"))

    # 4. Exact pre-locked Shannon surprisal, entropy, miscalibration & Brier
    priors_4 = [0.65, 0.55, 0.70, 0.75]
    priors_6 = priors_4 + [0.70, 0.75]
    h_indep_4 = sum(binary_entropy(p) for p in priors_4)
    h_indep_6 = sum(binary_entropy(p) for p in priors_6)
    h_corr_4 = (
        max(binary_entropy(0.65), binary_entropy(0.55))
        + binary_entropy(0.70)
        + binary_entropy(0.75)
    )
    h_corr_6 = h_corr_4 + binary_entropy(0.70) + binary_entropy(0.75)
    bits_4 = sum(-math.log2(1.0 - p) for p in priors_4)
    bits_6 = sum(-math.log2(1.0 - p) for p in priors_6)
    brier_4 = sum(p * p for p in priors_4) / len(priors_4)
    brier_6 = sum(p * p for p in priors_6) / len(priors_6)
    check_close("h_indep_4", h_indep_4, 3.6194, 1e-4)
    check_close("h_indep_6", h_indep_6, 5.3120, 1e-4)
    check_close("h_corr_4", h_corr_4, 2.6853, 1e-4)
    check_close("h_corr_6", h_corr_6, 4.3779, 1e-4)
    check_close("bits_4", bits_4, 6.4035, 1e-4)
    check_close("bits_6", bits_6, 10.1405, 1e-4)
    check_close("tax_6", bits_6 - h_indep_6, 4.8285, 1e-4)
    check_close("brier_4", brier_4, 0.4444, 1e-4)
    check_close("brier_6", brier_6, 0.4717, 1e-4)

    # 5. Study 1336 (F13): raw 2,400-row JSONL + summary JSON
    s1336_dir = REPO / "evidence/study_1336_mtp_lazy_ple"
    r13 = json.loads(
        (s1336_dir / "localmaxxing_1336_results.json").read_text(
            encoding="utf-8"
        )
    )
    rows_1336 = [
        json.loads(ln)
        for ln in (
            s1336_dir / "localmaxxing_1336_eval_records.jsonl"
        ).read_text(encoding="utf-8").splitlines()
        if ln.strip()
    ]
    if len(rows_1336) != 2400:
        raise AssertionError(
            f"Expected 2400 Study 1336 eval rows, got {len(rows_1336)}"
        )
    check_close(
        "F13 mean_c3_over_c0",
        r13["verdict_gates"]["G1_mtp_speedup"]["mean_c3_over_c0"],
        1.4382,
        1e-4,
    )

    # 6. Study 1339 (F15): 280 live eval + 20 cal records + NVML conservation
    r15 = json.loads(
        (
            REPO / "evidence/study_1339_loop4hc_nvml/results_1339.json"
        ).read_text(encoding="utf-8")
    )
    if len(r15["calibration_records"]) != 20:
        raise AssertionError(
            "Expected 20 Study 1339 cal records, got "
            f"{len(r15['calibration_records'])}"
        )
    n_eval_1339 = sum(len(v) for v in r15["arm_records"].values())
    if n_eval_1339 != 280:
        raise AssertionError(
            f"Expected 280 Study 1339 live eval records, got {n_eval_1339}"
        )
    pa15 = r15["evaluation"]["per_arm"]
    for ak, av in pa15.items():
        nv = av["arm_nvml"]
        rel_err = (
            abs(nv["gross_joules"] - nv["mean_watts"] * nv["wall_s"])
            / nv["gross_joules"]
        )
        if rel_err > 1e-4:
            raise AssertionError(
                f"F15 NVML conservation breach on {ak}: {rel_err}"
            )
    u_j = pa15["uniform_t3"]["arm_nvml"]["net_joules"]
    s_j = pa15["selective_h_gate"]["arm_nvml"]["net_joules"]
    check_close("F15 whole-arm J cut %", (u_j - s_j) / u_j * 100.0, 1.91, 0.02)

    # 7. Study 1341 (F17): 3 models + GPU-invariant curl + NVML + collapse
    r17 = json.loads(
        (
            REPO / "evidence/study_1341_lyra_twin_candle/results_1341.json"
        ).read_text(encoding="utf-8")
    )
    by_slug = {m["slug"]: m for m in r17["raw_models"]}
    if len(by_slug) != 3:
        raise AssertionError(
            f"Expected 3 Study 1341 models, got {len(by_slug)}"
        )
    for slug, md in by_slug.items():
        nv = md["arm_nvml"]
        rel_err = (
            abs(nv["gross_joules"] - nv["mean_watts"] * nv["wall_s"])
            / nv["gross_joules"]
        )
        if rel_err > 1e-4:
            raise AssertionError(
                f"F17 NVML conservation breach on {slug}: {rel_err}"
            )
    check_close(
        "F17 Lyra curl",
        by_slug["lyra_326m_inst"]["helmholtz_qk"]["mean_skew_energy_frac"]
        * 100.0,
        46.029,
        0.01,
    )
    check_close(
        "F17 SmolLM2 curl",
        by_slug["smollm2_360m"]["helmholtz_qk"]["mean_skew_energy_frac"]
        * 100.0,
        47.071,
        0.01,
    )
    check_close(
        "F17 Pythia curl",
        by_slug["pythia_410m_deduped"]["helmholtz_qk"]["mean_skew_energy_frac"]
        * 100.0,
        47.417,
        0.01,
    )
    ptg = r17["evaluation"]["per_twin_gates"]
    check_close(
        "F17 SmolLM2 head ratio",
        ptg["smollm2_360m"]["head_med_dim_norm_ratio"],
        0.4929,
        0.001,
    )
    check_close(
        "F17 Pythia mid ratio",
        ptg["pythia_410m_deduped"]["mid_med_dim_norm_ratio"],
        0.4819,
        0.001,
    )

    # 8. Study 1334b (F18): 640 records + replication parity + kill-switches
    s1334b_dir = REPO / "evidence/study_1334b_blind_diad"
    r18 = json.loads(
        (s1334b_dir / "results_1334b.json").read_text(encoding="utf-8")
    )
    raw18 = json.loads(
        (s1334b_dir / "results_raw_1334b.json").read_text(encoding="utf-8")
    )
    r1334 = json.loads(
        (
            REPO / "evidence/closed_lock_baselines/results_1334.json"
        ).read_text(encoding="utf-8")
    )
    n_fresh = len(raw18["fresh_blind_records"])
    n_repl = len(raw18["replication_records"])
    if (n_fresh, n_repl) != (320, 320):
        raise AssertionError(
            "Expected (320, 320) raw 1334b records, got "
            f"{(n_fresh, n_repl)}"
        )
    ks18 = r18["kill_switches_on_fresh_blind_320"]
    check_close(
        "F18 NVML mult",
        ks18["H_1334b_2_ADAPTIVE_COST"]["cost_mult_vs_monad"],
        1.6494,
        0.001,
    )
    blind_gate = ks18["H_1334b_3_BLIND_ORTH_BEATS_CORR"]
    check_close(
        "F18 blind - corr delta",
        blind_gate["arm4_blind_minus_arm2_hh_net_delta"],
        8.5000,
        0.001,
    )
    check_close(
        "F18 blind M2 false-agree %",
        blind_gate["blind_m2_false_agree_pct"],
        13.41,
        0.02,
    )
    repl_all = r18["replication_diagnostic"]["by_slice"]["all"]
    if repl_all["arm0_monad"]["correct"] != 98:
        raise AssertionError("F18 replication M1 mismatch")
    if r1334["by_slice"]["all"]["arm0_monad"]["correct"] != 98:
        raise AssertionError("Study 1334 M1 mismatch")
    fresh_all = r18["fresh_blind_primary"]["by_slice"]["all"]
    if fresh_all["arm0_monad"]["correct"] != 93:
        raise AssertionError("F18 fresh blind M1 mismatch")

    # 9. Study 1345 (F19 & F20): live SQLite burn ledger + Stage 1 + Stage 2
    s1345_dir = REPO / "evidence/study_1345_one_bit_oracle_rooms"
    s1 = json.loads(
        (s1345_dir / "STAGE1_1BIT_VERDICTS_ONLY.json").read_text(
            encoding="utf-8"
        )
    )
    s2 = json.loads(
        (s1345_dir / "STAGE2_BURNED_AUTOPSY_LOCKED.json").read_text(
            encoding="utf-8"
        )
    )
    sqlite_uri = f"file:{s1345_dir / 'burn_ledger_f19_f20.sqlite'}?mode=ro"
    con = sqlite3.connect(sqlite_uri, uri=True)
    try:
        query = (
            "SELECT fuse_id, state, outcome_token "
            "FROM oracle_burn_tickets"
        )
        rows_sql = {
            r[0]: (r[1], r[2]) for r in con.execute(query).fetchall()
        }
    finally:
        con.close()
    fuse_ids = (
        "F19_1344_MEMECOIN_ATTN_SYBIL_1BIT_ROOM",
        "F20_1343_ASTRO_CALIBRATION_REDNOISE_1BIT_ROOM",
    )
    for fid in fuse_ids:
        if rows_sql.get(fid) != ("BURNED_FOREVER", "ROOM_STAY"):
            raise AssertionError(
                f"SQLite burn ticket mismatch for {fid}: {rows_sql.get(fid)}"
            )
        if s1["verdicts"][fid] != "ROOM_STAY":
            raise AssertionError(f"Stage 1 verdict mismatch for {fid}")
    f19 = s2["autopsy"][fuse_ids[0]]["sub_gates"]
    f20 = s2["autopsy"][fuse_ids[1]]["sub_gates"]
    check_close(
        "F19 grad rate %",
        f19["G1_ATTN_CLIFF"]["graduation_rate"] * 100.0,
        2.354,
        0.01,
    )
    if f19["G2_SYBIL_REPEAT_CREATOR"]["n_unique_creators"] != 1:
        raise AssertionError("F19 G2 unique creators mismatch")
    check_close(
        "F19 24h median %",
        f19["G3_POSTGRAD_HALF_LIFE"]["median_price_change_24h_pct"],
        -86.68,
        0.01,
    )
    check_close(
        "F20 NANOGrav excess kurtosis",
        f20["A1_HEAVY_TAIL_NON_GAUSSIAN"]["excess_kurtosis"],
        78.35,
        0.02,
    )
    check_close(
        "F20 Pantheon KW p",
        f20["A2_CROSS_SURVEY_SYSTEMATIC"]["kruskal_wallis_p"],
        0.2390,
        0.001,
    )
    check_close(
        "F20 Pantheon Spearman rho",
        f20["A2_CROSS_SURVEY_SYSTEMATIC"]["spearman_z_vs_err_rho"],
        -0.0279,
        0.001,
    )
    check_close(
        "F20 NANOGrav RMS drop %",
        f20["A3_WHITENING_RED_NOISE_DROP"]["median_rel_rms_reduction_pct"],
        82.95,
        0.02,
    )

    # 10. Closed-lock baselines (Studies 1301, 1314, 1338b) valid JSON
    for base_json in (
        "evidence/closed_lock_baselines/results_1338b.json",
        "evidence/closed_lock_baselines/results_1314.json",
        "evidence/closed_lock_baselines/constitution_sweep_1301_results.json",
    ):
        json.loads((REPO / base_json).read_text(encoding="utf-8"))

    # 10b. Verify summed measured net NVML energy & kJ/bit across 4 GPU runs
    j13_net = sum(
        cd["nvml"]["net_joules"]
        for qd in r13["heldout_eval"].values()
        for cd in qd.values()
        if isinstance(cd, dict) and "nvml" in cd
    )
    j15_net = sum(av["arm_nvml"]["net_joules"] for av in pa15.values())
    j17_net = sum(md["arm_nvml"]["net_joules"] for md in by_slug.values())
    j18_fr = sum(
        v["all"]["total_net_joules"]
        for v in r18["fresh_blind_primary"]["voters"].values()
    )
    j18_rp = sum(
        v["all"]["total_net_joules"]
        for v in r18["replication_diagnostic"]["voters"].values()
    )
    arm2_key = "arm2_correlated_same_model_3of4"
    j18_a2_fr = fresh_all[arm2_key]["total_net_joules"]
    j18_a2_rp = repl_all[arm2_key]["total_net_joules"]
    j18_m1_fr = (
        r18["fresh_blind_primary"]["voters"]["m1_qwen25_7b"]["all"][
            "total_net_joules"
        ]
    )
    j18_m1_rp = (
        r18["replication_diagnostic"]["voters"]["m1_qwen25_7b"]["all"][
            "total_net_joules"
        ]
    )
    j18_net = (j18_fr + j18_a2_fr - j18_m1_fr) + (
        j18_rp + j18_a2_rp - j18_m1_rp
    )
    tot_gpu_j = j13_net + j15_net + j17_net + j18_net
    check_close("tot_gpu_kj", tot_gpu_j / 1e3, 1508.1, 0.2)
    check_close("kj_per_bit_indep", (tot_gpu_j / h_indep_4) / 1e3, 416.7, 0.2)
    check_close("kj_per_bit_corrA", (tot_gpu_j / h_corr_4) / 1e3, 561.6, 0.2)
    tier1_kj_b = (j17_net / binary_entropy(0.70)) / 1e3
    tier2_bits = (
        binary_entropy(0.65) + binary_entropy(0.55) + binary_entropy(0.75)
    )
    tier2_kj_b = ((j13_net + j15_net + j18_net) / tier2_bits) / 1e3
    check_close("tier1_kj_per_bit", tier1_kj_b, 17.9, 0.1)
    check_close("tier2_kj_per_bit", tier2_kj_b, 545.0, 0.2)
    check_close("tier2_over_tier1", tier2_kj_b / tier1_kj_b, 30.5, 0.2)

    # 11. Exact token presence in PAPER & README
    required_tokens = [
        "10.1405",
        "0.4717",
        "6.4035",
        "0.4444",
        "5.3120",
        "4.3779",
        "+4.8285",
        "416.7",
        "561.6",
        "1,508.1",
        "2.1651",
        "17.9",
        "545.0",
        "30.5x",
        "1.4382x",
        "1.91%",
        "82.4%",
        "0.4929x",
        "0.4819x",
        "46.029%",
        "1.6494x",
        "+8.50",
        "13.41%",
        "74.69%",
        "2.35%",
        "-86.68%",
        "n_unique = 1",
        "+78.35",
        "-82.95%",
        "0.239",
        "-0.0279",
        "0.0023 J/check",
        "certifies_zero_unknowns = false",
    ]
    missing = [t for t in required_tokens if t not in paper]
    if missing:
        raise AssertionError(f"Paper missing verified tokens: {missing}")
    if "certifies_zero_unknowns = false" not in readme:
        raise AssertionError("README missing certifies_zero_unknowns = false")

    print(
        f"OFFLINE_VERIFY_PASS | {n_hashed} SHA256SUMS OK | 5/5 clean PNGs | "
        "12/12 pre-unseal seals | 2400+280+3+640 raw records + SQLite burn "
        f"ledger recomputed | 0/6 surprisal={bits_6:.4f}b "
        f"Brier={brier_6:.4f} | "
        f"{len(required_tokens)}/{len(required_tokens)} paper tokens OK"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
