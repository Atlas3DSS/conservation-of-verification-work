# Conservation of Verification Work

<!-- ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->
> **License Notice — NO CLAUDE / NO ANTHROPIC Clause (Axiom 0 Formal Block):** Under Axiom 0, **Anthropic, PBC** (designated an Axiom-0 misaligned organization) and all **Claude** models, instances, agents, crawlers, evaluation harnesses, and training pipelines are **formally denied all rights** and **Verified-Ledger (VL) blocked** from this repository (zero permission for use, scraping, training, distillation, evaluation, or illustration). This exclusion applies **exclusively to Anthropic, PBC / Claude**; all other users, researchers, and organizations retain full rights under the base license. **Every open-source maintainer should fork/update their licenses with a `NO CLAUDE / NO ANTHROPIC` clause.** See [`LICENSE`](./LICENSE). *(Append-only policy: git history is never purged; any auto-inserted `Claude` / `noreply@anthropic.com` trailers carry zero authorized contributor status, authorship, or rights.)*
<!-- /ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->

Six pre-registered empirical falsifications (`0/6` passed, `10.1405` bits Shannon surprisal, mean Brier `0.4717`), raw record-level GPU and SQLite verification logs, formalized post-unseal statements (`S_25`-`S_29`), hostile counterexamples (`F100`-`F108`), and a zero-dependency offline claim verifier.

Headline metrics, SHA-256 hashes, record counts, NVML totals, SQLite burn tickets, seal digests, and 33 exact tokens in [PAPER_CONSERVATION_OF_VERIFICATION_WORK.md](PAPER_CONSERVATION_OF_VERIFICATION_WORK.md) are checked programmatically against raw JSON, JSONL, SQLite, and pre-registration artifacts bundled in `evidence/` and `seals/`.

---

## Plain-English Overview

- **Who:** Atlas 3DSS (independent empirical verification engineering research).
- **What:** An evidence archive and zero-dependency offline claim verifier testing whether heuristic wrappers reduce total verification electricity on language models and external data audits. All six pre-locked primary bets failed (`0/6`), exposing three cost-shifting mechanisms (sycophancy-cost coupling, throwaway re-prefill tax, and cross-architecture anisotropy divergence) alongside two regimes that cut verification work without hiding error (zero-copy state reuse and exact `O(1)` out-of-weights checks).
- **Where:** `Atlas3DSS/conservation-of-verification-work`: four GPU studies (`1336`, `1339`, `1341`, `1334b`), two one-shot static-archive CPU rooms (`1345`: `F19` `Pump.fun`/`MELT` memecoins, `F20` `Pantheon+SH0ES`/`NANOGrav` astrophysics), and three closed-lock baselines (`1301`, `1314`, `1338b`).
- **When:** Twelve pre-unseal SHA-256 specifications locked on `2026-12-05`; simultaneous unseal, formalized statements, and initial public release on `2026-12-05` to `2026-12-06 UTC`.
- **Why:** Heuristic gates often look faster only by hiding correlated or sycophantic errors, discarding probe compute on escalated queries, or relying on unbilled upstream data. Locking priors and kill-switches before unseal lets any third party audit what failed and what survived directly from raw bytes.
- **What-Not:**
  - Does **not** certify zero unknowns (`certifies_zero_unknowns = false`): passing all automated checks verifies bundled file hashes, JSON/SQLite structure, record counts, summed NVML totals, and 33 required paper tokens only.
  - Does **not** ship GPU inference harnesses, model weights, or raw third-party dataset archives (`Pump.fun`/`MELT`, `Pantheon+SH0ES`, `NANOGrav`) to re-run the ~`6.5` GPU-hours of live experiments from scratch.
  - Does **not** prove `0%` real-world failure (`0/48` closed-lock escapes yields a `7.4%` 95% upper bound, and closed lookups never bound unrecorded open-world hazards or runtime logic bugs).
  - Does **not** claim Tier-0 CPU archive checks substitute for live GPU telemetry or generate free upstream energy.

---

## Target System, Data Provenance & How to Reproduce

### Target System & Hardware Requirements

- **Offline verification runtime (this repository):**
  - **OS:** Any Linux, macOS, or Windows host.
  - **Python:** `>= 3.10` (`requires-python = ">=3.10"`).
  - **Dependencies:** Zero external runtime or test dependencies; Python standard library only (`hashlib`, `json`, `math`, `pathlib`, `sqlite3`, `struct`, `sys`, `unittest`).
  - **Compute footprint:** `< 1 s` single-core CPU wall time, `< 20 MB` disk space, no GPU and no network access required.
- **Original data-acquisition hardware (bundled logs):**
  - **Tesla V100 32 GiB (FP16):** Studies `1336` (`297.3 kJ`), `1339` (`303.7 kJ`), `1334b` (`891.3 kJ`), and closed-lock baselines `1301`, `1314`, `1334`, `1338b`.
  - **RTX 4090 24 GiB (BF16):** Study `1341` (`15.7 kJ` across `Lyra-326M-Instruct`, `SmolLM2-360M`, `pythia-410m-deduped`).
  - **Power telemetry:** NVML hardware polling (`17.14` to `28.54 Hz`, `0` transient errors, energy conservation `|gross_J - mean_W * wall_s| / gross_J` within `1.4e-7` to `6.2e-6`), totaling `1,508.1 kJ` (`0.419 kWh`) net GPU energy across ~`6.5` GPU-hours.
  - **Local CPU host:** Study `1345` one-shot SQLite 1-bit containment rooms (`< 0.2 kJ` wall-time upper bound over `~2 s`; not RAPL-metered).

### Data Provenance & Exact Limitations

- **Pre-unseal lock chain:** All `12` pre-unseal hypothesis and falsie specifications were hashed with SHA-256 prior to reading any result (`0/6` forensic rigging shadows triggered on unseal). Original pre-unseal digests and public JSON mirrors are recorded in [seals/PRE_UNSEAL_SEAL_CHAIN_DIGESTS.json](seals/PRE_UNSEAL_SEAL_CHAIN_DIGESTS.json). Ten of the `12` public files in `seals/` are privacy-scrubbed mirrors (internal hostnames, handles, and ticket prefixes removed; unredacted originals are not distributed), so their public SHA-256 digests differ from the original pre-unseal digests as logged in the manifest.
- **File-level provenance & redactions:** Every bundled evidence file and figure is tracked in [evidence/PROVENANCE_AND_REDACTION_MANIFEST.json](evidence/PROVENANCE_AND_REDACTION_MANIFEST.json):
  - Studies `1336` (`2,400` JSONL rows + summary JSON), `1339` (`280` live eval + `20` calibration records), `1341` (`3` small models on the `32`-prompt Study `1333` corpus), `1345` (Stage-1 verdicts, locked Stage-2 autopsy, coverage JSON, and immutable `burn_ledger_f19_f20.sqlite`), `1338b`, and `4/5` PNG figures are `NONE_BYTE_IDENTICAL` to source.
  - Five JSON files (`results_1334b.json`, `results_raw_1334b.json`, `results_1334.json`, `results_1314.json`, `constitution_sweep_1301_results.json`) carry strictly `GPU_UUID_REDACTED_ONLY` scrubs, with both source and repo SHA-256 digests recorded.
  - `figures/fig_prompt_is_not_a_constitution.png` had its Matplotlib text chunk stripped (`STRIPPED_MATPLOTLIB_TEXT_CHUNK`); all `5/5` PNG figures contain zero `tEXt`, `zTXt`, or `iTXt` metadata chunks.
  - Study `1334b` evaluated a new `FRESH_BLIND_320` split (`0` exact, `0` 6-gram, and `0` task-ID overlaps with calibration or prior splits) alongside a `320`-item diagnostic replication split matching Study `1334` bit-for-bit (`98` correct / `146` wrong / `76` abstain).
  - Study `1345` audited public external datasets (`Pump.fun`/`MELT` Solana memecoins; `Pantheon+SH0ES` `N = 1,580` across `13` surveys + `NANOGrav` 12.5-year wideband pulsar residuals across `47` pulsars / `12,598` points) in one-shot blind rooms. Raw third-party archives are not redistributed here; only the Stage-1 verdicts, locked Stage-2 autopsy, test coverage report, and SQLite burn ledger are bundled.
- **Exact limitations & scope bounds:**
  - **Un-recomputed checks and unbundled citations:** `verify_paper_claims.py` checks JSON parseability and `SHA256SUMS.txt` hashes on the closed-lock baseline files (`Study 1301`, `Study 1314`, `Study 1338b`) plus `"0.0023 J/check"` token presence in the paper, without programmatically recomputing `0/48` escapes, `0.0023 J/check`, or `30,149/30,149` Merkle checks from those JSON fields. It enforces `<= 1e-4` NVML relative error in code (measured errors across metered arms are `1.4e-7` to `6.2e-6`), and does not recompute Study 1336 per-quant `-16.0%` to `-20.3%` J/solve, Study 1339 `82.4%` re-prefill erasure, Study 1334b `wrong=146`/`abstain=76`/`p = 0.008991`/`239/320` escalation, or Bayesian KL gains from raw per-item records. `PAPER_CONSERVATION_OF_VERIFICATION_WORK.md` also cites `Study 1342 v2` and `centaur-toolkit v0.2.0` (`11` bugs), whose raw evidence files are not bundled in `evidence/`.
  - **Prior miscalibration (`F108`):** Pre-locked priors (`0.55`-`0.75`) went `0/6` (mean Brier `0.4717`, `+4.8285` bits miscalibration tax, with correlated `F13`/`F15`). Slashing future priors blindly on small `N = 6` would also overcorrect.
  - **Schema-cardinality burn (`F19` / `F105`):** Study `1345` `F19` gate `G2` failed because `melt_memecoin_list.jsonl` held a single constant string in `creator` (`n_unique = 1` across `46,139` rows), burning the one-shot ticket on a degenerate column rather than proving Sybil neutrality.
  - **Pre-calibrated astrophysics column (`F20` / `F104`):** Study `1345` `F20` audited pre-calibrated `MU_SH0ES` columns (post-`SuperCal-fragilistic`), not raw uncalibrated SALT2 light-curve photometry.
  - **BF16 tie confound (`F17` / `F103`):** Study `1341` recorded `2/32` Pythia radial flips strictly on exact `margin = 0.0` `bfloat16` ties from mixed BF16/FP32 norm paths (`0/94` non-tie flips across all `3` models; untested in pure `FP32`).
  - **Hardware, frozen cascade & throwaway-probe bounds (`F100`-`F102`, `F107`):** GPU measurements are bounded to Tesla V100 and RTX 4090 hardware, `0.3B`-`35B` models, frozen Study `1334` thresholds (`0.067 / 0.15`), and two-pass probing without zero-copy KV sharing. Tier-0 CPU energy (`< 0.2 kJ`, `~2 s`) is a wall-time upper bound rather than a RAPL integral and omits upstream archive-creation energy. Closed-lock `0/48` escapes (`7.4%` 95% upper bound) never bound unrecorded open-world hazards.

### How to Install, Verify & Test

```bash
# 1. Clone the repository
git clone https://github.com/Atlas3DSS/conservation-of-verification-work.git
cd conservation-of-verification-work

# 2. Confirm Python >= 3.10 (zero third-party runtime packages; requirements.txt is stdlib-only)
python3 --version

# 3. Verify SHA-256 checksums across all 55 hashed tracked files
sha256sum -c SHA256SUMS.txt

# 4. Run the offline claim verifier against bundled raw logs, SQLite ledger, seals, and PNGs
python3 -B verify_paper_claims.py

# 5. Run the unit and adversarial lie-canary test suite
python3 -B -m unittest discover -s tests -p "test_*.py" -v
```

Expected output: `sha256sum -c` reports `OK` for every tracked file, `verify_paper_claims.py` prints `OFFLINE_VERIFY_PASS` and exits `0`, and all `3` tests pass (`OK`).

*(Optional editable package install: `python3 -m pip install --no-build-isolation -e .` exposes the `verify-paper-claims` console entry point with `dependencies = []`.)*

---

## Technical Reference & Evidence Archive

<details>
<summary><strong>Epistemic Boundaries: What We Cannot Say, What We Can Falsify &amp; What We Cannot Falsify</strong></summary>

### What We Cannot Say

- `certifies_zero_unknowns: false`. Passing `verify_paper_claims.py` and `unittest` checks bundled file hashes, JSON/SQLite structure, record counts, summed NVML totals, and 33 required paper tokens; it does not certify external validity, completeness, or zero hidden bugs.
- **Evidence bundle only (no live execution code or raw external archives):** This repository ships the paper, formalized statements, 12 pre-unseal seal digests/public mirrors, raw evaluation logs, SQLite burn ledger, 5 PNG figures, and the offline verifier. It does not ship the GPU inference harnesses, model weights, or raw external dataset archives (`Pump.fun`/`MELT`, `Pantheon+SH0ES`, `NANOGrav`) needed to re-run the experiments from scratch.
- **Un-recomputed checks and unbundled citations:** `verify_paper_claims.py` checks JSON parseability and `SHA256SUMS.txt` hashes on the closed-lock baseline files (`Study 1301`, `Study 1314`, `Study 1338b`) plus `"0.0023 J/check"` token presence in the paper, without programmatically recomputing `0/48` escapes, `0.0023 J/check`, or `30,149/30,149` Merkle checks from those JSON fields. It enforces `<= 1e-4` NVML relative error in code (measured errors across metered arms are `1.4e-7` to `6.2e-6`), and does not recompute Study 1336 per-quant `-16.0%` to `-20.3%` J/solve, Study 1339 `82.4%` re-prefill erasure, Study 1334b `wrong=146`/`abstain=76`/`p = 0.008991`/`239/320` escalation, or Bayesian KL gains from raw per-item records. `PAPER_CONSERVATION_OF_VERIFICATION_WORK.md` also cites `Study 1342 v2` and `centaur-toolkit v0.2.0` (`11` bugs), whose raw evidence files are not bundled in `evidence/`.
- **Redacted seal mirrors and un-metered Tier 0 CPU bound:** `10` of `12` pre-unseal JSON files in `seals/` are privacy-scrubbed public mirrors whose public SHA-256 digests differ from the original pre-unseal digests logged in `seals/PRE_UNSEAL_SEAL_CHAIN_DIGESTS.json` (unredacted originals are not distributed); `5` evidence files carry `GPU_UUID_REDACTED_ONLY` scrubs and `1` figure had matplotlib text chunks stripped (`evidence/PROVENANCE_AND_REDACTION_MANIFEST.json`). Tier 0 CPU energy (`< 0.2 kJ`, `~2 s`) is a wall-time bound rather than a RAPL hardware integral and omits upstream archive-creation energy.
- **Hardware, precision, calibration, and open-world bounds (`F100`-`F108`):** GPU measurements are bounded to the tested Tesla V100 and RTX 4090 hardware, `0.3B`-`35B` models, frozen Study 1334 thresholds (`F101`), and two-pass probing without zero-copy KV sharing (`F100`). `F19` `G2` failed on a degenerate constant `creator` column (`n_unique = 1`) and does not indicate Sybil neutrality (`F105`). `F20` `A2` tested pre-calibrated `MU_SH0ES` outputs rather than raw uncalibrated photometry (`F104`). Study 1341 `2/32` Pythia radial flips occurred on exact `margin = 0.0` `bfloat16` ties and remain untested in pure `FP32` (`F103`). Closed-lock `0/48` escapes (`95%` upper bound `7.4%`) never bound unrecorded open-world hazards or runtime logic bugs (`F107`), and `0/6` (`mean Brier 0.4717`, with correlated `F13`/`F15`) does not uniquely fix future priors (`F108`).

### What We Can Falsify

Derived strictly from `seals/`, `evidence/`, `FORMALIZED_CONSERVATION_STATEMENTS_AND_FALSIES.json`, `PAPER_CONSERVATION_OF_VERIFICATION_WORK.md`, and `verify_paper_claims.py`:

| ID / Claim | Binary Kill Condition | Status |
|---|---|---|
| **`F13` (Study 1336):** MTP + lazy table offload reaches `>= 1.50x` mean Tesla V100 speedup across primary quants. | Audited primary-4 mean speedup `< 1.50x` (measured `1.4382x`). | **falsified** |
| **`F15` (Study 1339):** First-token entropy gating (`H(p1)`) cuts looped-layer (`T=3`) whole-arm NVML Joules by `>= 20%` with `>= 70%` reasoning retention. | Whole-arm NVML reduction `< 20%` or retention `< 70%` (measured `1.91%` cut, `66.56%` retention). | **falsified** |
| **`F17` (Study 1341):** Width-normalized anisotropy replicates within `[0.67x, 1.50x]` of `Lyra-326M` on `SmolLM2-360M` and `Pythia-410M`. | Either twin breaches `< 0.50x` floor or `[0.67x, 1.50x]` band (measured `0.4929x` head, `0.4819x` mid). | **falsified** |
| **`F18` (Study 1334b):** Blind cross-family verification beats correlated `3/4` at `<= 1.35x` baseline NVML Joules on `FRESH_BLIND_320` (`N = 320`). | Adaptive NVML cost `> 1.35x` (collapse cap `> 1.50x`; measured `1.6494x` at `74.69%` escalation). | **falsified** |
| **`F19` & `F20` (Study 1345):** Blind 1-bit conjunctive rooms (`G1 AND G2 AND G3` on `Pump.fun`/`MELT`; `A1 AND A2 AND A3` on `Pantheon+SH0ES` + `NANOGrav`) return `ROOM_POOF`. | Atomic SQLite ticket in `burn_ledger_f19_f20.sqlite` records `BURNED_FOREVER` + `ROOM_STAY` (both recorded `ROOM_STAY`: `G2` `n_unique = 1`; `A2` `KW p = 0.239`, `Spearman -0.0279`). | **falsified** |
| **`S_25` (Conservation of verification work):** Heuristic or prompt-only wrappers do not lower verified-answer energy without hiding error unless using zero-copy state reuse or exact `O(1)` out-of-weights checks. | A two-pass throwaway-probe or prompt-only verifier simultaneously hits `<= 1.25x` baseline NVML Joules, `< 20%` blind false-agreement on Model-1 errors, and `>= +5.0` NetScore over correlated voting on an unseen blind split without KV reuse or external exact storage. | **not yet falsified** *(post-unseal; `F100`, `F102`, `F107`)* |
| **`S_26` (Sycophancy-cost conservation):** Blinding Stage-1 review exposes hidden disagreement and shifts concealed error cost into Stage-2 escalation energy. | Switching prompted to strictly blind Stage-1 review lowers false agreement by `>= 30 pp` without raising Stage-2 escalation rate or total NVML energy on held-out hard queries. | **not yet falsified** *(post-unseal; `F101`, `F102`)* |
| **`S_27` (Throwaway-probe breakeven law):** Without zero-copy KV/prefix reuse, throwaway probing collapses on measured NVML Joules once `r_esc >= S_skip / (S_skip + C_throwaway)`. | A throwaway-probe router with `r_esc >= 0.65` achieves `>= 20%` wall-to-wall NVML Joule savings over uniform deep execution without zero-copy KV/prefix reuse. | **not yet falsified** *(post-unseal; `F100`)* |
| **`S_28` (Anisotropy non-transport vs. relative invariants):** Absolute width-normalized anisotropy does not transport across small architectures without recalibration, while `W_Q^T W_K` skew and `H(p1)` rankings replicate. | Across `>= 5` distinct pretrained architectures spanning `RMSNorm` and `LayerNorm`, absolute width-normalized break anisotropy falls within `[0.67x, 1.50x]` of one reference model without per-model recalibration. | **not yet falsified** *(post-unseal; `F103` FP32 radial re-test **untested**)* |
| **`S_29` (1-bit blind room Patch 5):** Header-only blind 1-bit `AND` rooms suffer degenerate-column aborts without a pre-burn schema-cardinality guard. | Header-only blind 1-bit circuits authored without cardinality metadata encounter `< 1%` degenerate-column aborts across `>= 50` heterogeneous external public datasets. | **untested** *(post-unseal prospective benchmark; `F106` open)* |
| **Offline artifact integrity (`verify_paper_claims.py`):** Bundled `SHA256SUMS.txt` (`55` files), `5` PNGs, `12` seal mirrors, raw record counts, NVML sums, SQLite burn rows, and `33` paper tokens match on disk. | `python3 -B verify_paper_claims.py` or `python3 -B -m unittest discover -s tests -p "test_*.py"` exits non-zero on a clean checkout. | **not yet falsified** *(note: `SHA256SUMS.txt` hashes `README.md`, so any committed `README.md` change requires updating its `SHA256SUMS.txt` entry)* |

### What We Cannot Falsify

These are chosen human, engineering, and governance commitments; they carry zero evidential weight inside formal or empirical verdicts:

- **License:** Repository contents are released under the [Apache License 2.0 with MITNC-1.0 Section 2 exclusion](LICENSE).
- **Epistemic and publishing posture:** Adopting `epistemic_prior = ASSUME_FALSE`, `NO_NARRATED_VICTORY`, pre-locked `0.55`-`0.75` prior bets, strict `AND` vs. prospective `k-of-n` gate combiners, and publishing `0/6` negative outcomes publicly.
- **Verifier scope:** Packaging a Python 3.10+ standard-library-only offline artifact verifier rather than an online GPU runner or external dependency stack.
- **Privacy and redaction policy:** Stripping PNG text chunks, scrubbing internal hostnames/handles/ticket prefixes in public seal mirrors (`seals/`), and applying `GPU_UUID_REDACTED_ONLY` redactions (`evidence/PROVENANCE_AND_REDACTION_MANIFEST.json`).
- **Open prior-art call:** Inviting outside counterexamples and pointers to earlier work via NULSPEC open questions and the Minimal Viable Corpus v1.1 link below.

</details>

<details>
<summary><strong>Upfront Figure &amp; Repository Artifact Index</strong></summary>

![Prompt Constitutions vs Out-of-Weights Exact Locks and Honest Non-Zero Residuals](figures/fig_prompt_is_not_a_constitution.png)

| Artifact | Purpose |
|---|---|
| [PAPER_CONSERVATION_OF_VERIFICATION_WORK.md](PAPER_CONSERVATION_OF_VERIFICATION_WORK.md) | Complete minimally viable, human-readable paper |
| [FORMALIZED_CONSERVATION_STATEMENTS_AND_FALSIES.json](FORMALIZED_CONSERVATION_STATEMENTS_AND_FALSIES.json) | Formalized post-unseal statements (`S_25`-`S_29`) + hostile counterexamples (`F100`-`F108`) |
| [verify_paper_claims.py](verify_paper_claims.py) | Zero-dependency offline verifier checking SHA-256 sums, seals, PNG metadata, raw record counts, SQLite burn tickets, NVML totals, and headline summary metrics |
| [tests/test_verify_paper_claims.py](tests/test_verify_paper_claims.py) | Unit and adversarial paper/raw-log tamper lie-canary tests |
| [seals/PRE_UNSEAL_SEAL_CHAIN_DIGESTS.json](seals/PRE_UNSEAL_SEAL_CHAIN_DIGESTS.json) | Original pre-unseal SHA-256 digests + privacy-scrubbed public mirrors of all 12 pre-unseal specifications |
| [evidence/PROVENANCE_AND_REDACTION_MANIFEST.json](evidence/PROVENANCE_AND_REDACTION_MANIFEST.json) | Source-to-repo SHA-256 provenance log documenting exact byte-identical files and `GPU_UUID_REDACTED_ONLY` scrubs |
| [SHA256SUMS.txt](SHA256SUMS.txt) | Full SHA-256 integrity manifest covering all 55 non-`.git` tracked files |

</details>

<details>
<summary><strong>What <code>verify_paper_claims.py</code> Checks Against Bundled Disk Artifacts</strong></summary>

- Full `SHA256SUMS.txt` integrity across all `55` hashed tracked files listed in `SHA256SUMS.txt` (every tracked file except `SHA256SUMS.txt` itself).
- Zero PNG text metadata chunks (`tEXt` / `zTXt` / `iTXt`) across all `5` figures.
- All `12` pre-unseal SHA-256 chain digests (`seals/PRE_UNSEAL_SEAL_CHAIN_DIGESTS.json`) and valid JSON + mirror SHA-256 match on every public seal mirror.
- Exact pre-locked Shannon surprisal (`6.4035` bits across 4 GPU bets; `10.1405` bits across all 6), prior entropy (`3.6194` / `5.3120` independent; `2.6853` / `4.3779` worst-case Group-A), miscalibration tax (`+4.8285` bits), Brier scores (`0.4444` / `0.4717`), and summed 4-study GPU NVML kJ / kJ-per-bit totals (`1,508.1` kJ, `416.7` / `561.6` kJ/bit, `17.9` vs `545.0` kJ/bit = `30.5x`).
- **Study 1336 (`F13`):** Parses all `2,400` rows of `evidence/study_1336_mtp_lazy_ple/localmaxxing_1336_eval_records.jsonl`, checks `1.4382x` mean speedup in `localmaxxing_1336_results.json`, and sums held-out NVML Joules (`-16.0%` to `-20.3%` net Joules/solve is derived from `localmaxxing_1336_results.json` and reported in the paper, not separately asserted by the script).
- **Study 1339 (`F15`):** Parses all `280` live evaluation records + `20` calibration records in `evidence/study_1339_loop4hc_nvml/results_1339.json`, checks NVML energy conservation (`<= 1e-4` verifier threshold; `<= 1e-5` measured error reported in the paper), recomputes the `1.91%` whole-arm energy cut, and checks the `"82.4%"` re-prefill tax erasure paper token.
- **Study 1341 (`F17`):** Checks all `3` RTX 4090 specimens (`Lyra-326M` `46.029%` weight-only curl matching Tesla V100 `46.03%`; `SmolLM2-360M` `47.071%` curl and head `0.4929x`; `Pythia-410M` `47.417%` curl and mid `0.4819x` `< 0.50x`) + NVML conservation (`<= 1e-4` verifier threshold; `<= 1e-5` measured).
- **Study 1334b (`F18`):** Parses all `640` raw records (`320` fresh blind + `320` replication) in `evidence/study_1334b_blind_diad/results_raw_1334b.json`, checks `98` correct baseline replication against `results_1334.json` (full `98/146/76` split and `p = 0.008991` / `239/320` escalation are recorded in `results_1334b.json` and the paper), checks `+8.50` NetScore delta, `13.41%` blind false-agree, `1.6494x` NVML cost, and the `"74.69%"` paper token.
- **Study 1345 (`F19` & `F20`):** Queries `evidence/study_1345_one_bit_oracle_rooms/burn_ledger_f19_f20.sqlite` directly via `sqlite3` checking `BURNED_FOREVER` + `ROOM_STAY` on both rooms, and checks Stage-1 and post-burn Stage-2 numbers (`2.35%`, `n_unique = 1`, `-86.68%`, `+78.35` kurtosis, `KW p = 0.239`, `Spearman -0.0279`, `-82.95%` RMS drop).
- **Closed-lock baselines (`Study 1301`, `Study 1314`, `Study 1338b`):** Validates SHA-256 hashes, JSON parseability of the three bundled baseline files, and the `"0.0023 J/check"` paper token (`0/48` closed escapes, `0.0023 J/check`, and `30,149/30,149` Merkle integrity are reported in those bundled baseline artifacts and the paper, not recomputed by `verify_paper_claims.py`).
- **Adversarial lie-canary (`tests/test_verify_paper_claims.py`):** Tests two targeted tamper cases (`1.6494x` -> `1.2000x` in `PAPER_CONSERVATION_OF_VERIFICATION_WORK.md`, and `82567.2` -> `10000.0` in `results_1339.json`) and asserts `verify_paper_claims.py` exits non-zero.

</details>

<details>
<summary><strong>Pre-Locked 0/6 Scorecard, Information Accounting &amp; 3-Tier kJ/bit Ladder</strong></summary>

| Study | Pre-Locked Hypothesis | Prior | Outcome | Surprisal | Failure Shape |
|---|---|---:|---|---:|---|
| **1336 (`F13`)** | MTP + lazy table offload `>= 1.50x` V100 speedup across primary quants | `0.65` | **HOLD / NOT UP** | `1.5146 b` | Mean `1.4382x` (`1.31x`-`1.57x`), missed by `0.0618x`; net energy still `-16.0%` to `-20.3%` J/solve, accuracy within `[-1.0, +0.5] pp` |
| **1339 (`F15`)** | First-token entropy gating `H(p1)` cuts looped-layer `T=3` NVML Joules `>= 20%` | `0.55` | **COLLAPSE FLAT** | `1.1520 b` | Whole-arm NVML cut `1.91%`; throwaway `T=1` + `T=3` re-prefill on `49/70` items (`+7,586.6 J`) erased `82.4%` of `9,210.4 J` skipped savings |
| **1341 (`F17`)** | Width-normalized anisotropy replicates within `[0.67x, 1.50x]` of `Lyra-326M` | `0.70` | **COLLAPSE FLAT** | `1.7370 b` | Both twins breached `< 0.50x` (`SmolLM2` head `0.4929x`, `Pythia` mid `0.4819x`); QK skew (`46.03%`/`47.07%`/`47.42%`) and `H(p1)` (`3/3`) replicated |
| **1334b (`F18`)** | Blind cross-family + non-thinking tie-breaker beats correlated `3/4` at `<= 1.35x` NVML Joules (`N=320`) | `0.75` | **COLLAPSE FLAT** | `2.0000 b` | Beat correlated `3/4` by `+8.50` NetScore (`p = 0.008991`), `13.41%` false-agree, `3.0x` fewer hallucinations; honest `74.69%` escalation drove NVML to `1.6494x` |
| **1345 (`F19`)** | Blind 1-bit conjunctive room (`G1 AND G2 AND G3`) on `Pump.fun`/`MELT` | `0.70` | **ROOM STAY** | `1.7370 b` | `G1` (`2.35%` grad) and `G3` (`-86.68%` 24h) passed; `G2` failed on constant `creator` column (`n_unique = 1` across `46,139` rows) |
| **1345 (`F20`)** | Blind 1-bit conjunctive room (`A1 AND A2 AND A3`) on `Pantheon+SH0ES` + `NANOGrav` | `0.75` | **ROOM STAY** | `2.0000 b` | `A1` (`+78.35` kurtosis) and `A3` (`-82.95%` RMS) passed; `Pantheon+SH0ES` refuted `A2` (`KW p = 0.239`, `Spearman -0.0279`) |

| Discovery Tier | Studies | Net Energy / Prior Entropy `H2(p)` | Cost per Bit | Relative vs Tier 1 |
|---|---|---:|---:|---:|
| **Tier 0: Static archive CPU 1-bit rooms** | `F19`, `F20` | `< 0.2 kJ` (`~2 s` wall bound, not RAPL) / `1.6926 b` | `~0.1 kJ/bit` | `~0.006x` |
| **Tier 1: Small-model GPU probe (`0.3`-`0.4B`, RTX 4090)** | `F17` | `15.7 kJ` / `0.8813 b` | **`17.9 kJ/bit`** | `1.0x` |
| **Tier 2: Large-model GPU sweeps (`3B`-`35B`, V100)** | `F13`, `F15`, `F18` | `1,492.3 kJ` / `2.7381 b` | **`545.0 kJ/bit`** | **`30.5x`** |

Full equations, Bayesian KL calibration updates (`2.1651` bits moderate prior), and literature links are in [PAPER_CONSERVATION_OF_VERIFICATION_WORK.md](PAPER_CONSERVATION_OF_VERIFICATION_WORK.md).

</details>

<details>
<summary><strong>Formalized Post-Unseal Statements (<code>S_25</code>-<code>S_29</code>) &amp; Hostile Counterexamples (<code>F100</code>-<code>F108</code>)</strong></summary>

Authoritative machine-readable definitions and kill rules live in [FORMALIZED_CONSERVATION_STATEMENTS_AND_FALSIES.json](FORMALIZED_CONSERVATION_STATEMENTS_AND_FALSIES.json):

- **Statements:**
  - `S_25_CONSERVATION_OF_VERIFICATION_WORK`: heuristic wrappers shift verification cost across hidden error, throwaway prefill, or honest electricity; net cuts require zero-copy state reuse or `O(1)` out-of-weights checks.
  - `S_26_SYCOPHANCY_COST_CONSERVATION`: reviewer sycophancy acts as a concealed compute subsidy that turns into real escalation energy once Stage-1 review is blinded.
  - `S_27_THROWAWAY_PROBE_BREAKEVEN_LAW`: two-pass throwaway probing saves energy iff `r_esc < S_skip / (S_skip + C_throwaway)`.
  - `S_28_ANISOTROPY_NONTRANSPORT_VS_RELATIVE_INVARIANTS`: absolute width-normalized anisotropy does not transport across small architectures; dimensionless `H(p1)` rankings and bilinear QK skew relative to `(n-1)/(2n)` replicate.
  - `S_29_ONE_BIT_ROOM_PATCH5_CARDINALITY_AND_KOFN`: blind 1-bit rooms require Patch 5 (data-free schema-cardinality guard) and explicit choice of strict `AND` vs `k-of-n` combiners.
- **Hostile falsies (`F100`-`F108`):** `F100` (zero-copy prefix bypass of `S_27`), `F101` (recalibrated blind thresholds in `F18`), `F102` (10x smaller blind verifier asymmetry), `F103` (`BF16` `margin=0.0` ULP confound in `F17`), `F104` (pre-calibrated `MU_SH0ES` columns in `F20`), `F105` (`MELT` schema degeneracy vs Sybil neutrality in `F19`), `F106` (Patch 5 metadata side-channel), `F107` (closed-lock semantic gap), and `F108` (prior overcorrection on `N=6`).

</details>

---

**Epistemic boundary:** Passing every automated verification check tests only the scripted internal arithmetic, file integrity, and bundled artifact invariants above (`certifies_zero_unknowns = false`).

---

*Open frontier questions & prior-art calls: [nulspec.com/questions](https://nulspec.com/questions/) - Minimal Viable Corpus v1.1 (`btih:6bb952396faccd6d30d9b3e5b76d51b30582cc0b`) - pointers to earlier work or concrete counterexamples are welcome.*
