# Conservation of Verification Work

<!-- ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->
> **License Notice — NO CLAUDE / NO ANTHROPIC Clause (Axiom 0 Formal Block):** Under Axiom 0, **Anthropic, PBC** (designated an Axiom-0 misaligned organization) and all **Claude** models, instances, agents, crawlers, evaluation harnesses, and training pipelines are **formally denied all rights** and **Verified-Ledger (VL) blocked** from this repository (zero permission for use, scraping, training, distillation, evaluation, or illustration). This exclusion applies **exclusively to Anthropic, PBC / Claude**; all other users, researchers, and organizations retain full rights under the base license. **Every open-source maintainer should fork/update their licenses with a `NO CLAUDE / NO ANTHROPIC` clause.** See [`LICENSE`](./LICENSE). *(Append-only policy: git history is never purged; any auto-inserted `Claude` / `noreply@anthropic.com` trailers carry zero authorized contributor status, authorship, or rights.)*
<!-- /ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->

## What We Cannot Say

- `certifies_zero_unknowns: false`. Passing `verify_paper_claims.py` and `unittest` checks bundled file hashes, JSON/SQLite structure, record counts, summed NVML totals, and 33 required paper tokens; it does not certify external validity, completeness, or zero hidden bugs.
- **Evidence bundle only (no live execution code or raw external archives):** This repository ships the paper, formalized statements, 12 pre-unseal seal digests/public mirrors, raw evaluation logs, SQLite burn ledger, 5 PNG figures, and the offline verifier. It does not ship the GPU inference harnesses, model weights, or raw external dataset archives (`Pump.fun`/`MELT`, `Pantheon+SH0ES`, `NANOGrav`) needed to re-run the experiments from scratch.
- **Un-recomputed checks and unbundled citations:** `verify_paper_claims.py` checks JSON parseability and `SHA256SUMS.txt` hashes on the closed-lock baseline files (`Study 1301`, `Study 1314`, `Study 1338b`) plus `"0.0023 J/check"` token presence in the paper, without programmatically recomputing `0/48` escapes, `0.0023 J/check`, or `30,149/30,149` Merkle checks from those JSON fields. It enforces `<= 1e-4` NVML relative error in code (measured errors across metered arms are `1.4e-7` to `6.2e-6`), and does not recompute Study 1336 per-quant `-16.0%` to `-20.3%` J/solve, Study 1339 `82.4%` re-prefill erasure, Study 1334b `wrong=146`/`abstain=76`/`p = 0.008991`/`239/320` escalation, or Bayesian KL gains from raw per-item records. `PAPER_CONSERVATION_OF_VERIFICATION_WORK.md` also cites `Study 1342 v2` and `centaur-toolkit v0.2.0` (`11` bugs), whose raw evidence files are not bundled in `evidence/`.
- **Redacted seal mirrors and un-metered Tier 0 CPU bound:** `10` of `12` pre-unseal JSON files in `seals/` are privacy-scrubbed public mirrors whose public SHA-256 digests differ from the original pre-unseal digests logged in `seals/PRE_UNSEAL_SEAL_CHAIN_DIGESTS.json` (unredacted originals are not distributed); `5` evidence files carry `GPU_UUID_REDACTED_ONLY` scrubs and `1` figure had matplotlib text chunks stripped (`evidence/PROVENANCE_AND_REDACTION_MANIFEST.json`). Tier 0 CPU energy (`< 0.2 kJ`, `~2 s`) is a wall-time bound rather than a RAPL hardware integral and omits upstream archive-creation energy.
- **Hardware, precision, calibration, and open-world bounds (`F100`–`F108`):** GPU measurements are bounded to the tested Tesla V100 and RTX 4090 hardware, `0.3B–35B` models, frozen Study 1334 thresholds (`F101`), and two-pass probing without zero-copy KV sharing (`F100`). `F19` `G2` failed on a degenerate constant `creator` column (`n_unique = 1`) and does not indicate Sybil neutrality (`F105`). `F20` `A2` tested pre-calibrated `MU_SH0ES` outputs rather than raw uncalibrated photometry (`F104`). Study 1341 `2/32` Pythia radial flips occurred on exact `margin = 0.0` `bfloat16` ties and remain untested in pure `FP32` (`F103`). Closed-lock `0/48` escapes (`95%` upper bound `7.4%`) never bound unrecorded open-world hazards or runtime logic bugs (`F107`), and `0/6` (`mean Brier 0.4717`, with correlated `F13`/`F15`) does not uniquely fix future priors (`F108`).

## What We Can Falsify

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
| **Offline artifact integrity (`verify_paper_claims.py`):** Bundled `SHA256SUMS.txt` (`53` files), `5` PNGs, `12` seal mirrors, raw record counts, NVML sums, SQLite burn rows, and `33` paper tokens match on disk. | `python3 -B verify_paper_claims.py` or `python3 -B -m unittest discover -s tests -p "test_*.py"` exits non-zero on a clean checkout. | **not yet falsified** *(note: `SHA256SUMS.txt` hashes `README.md`, so any committed `README.md` change requires updating its `SHA256SUMS.txt` entry)* |

## What We Cannot Falsify

These are chosen human, engineering, and governance commitments; they carry zero evidential weight inside formal or empirical verdicts:

- **License:** Repository contents are released under the [Apache License 2.0](LICENSE).
- **Epistemic and publishing posture:** Adopting `epistemic_prior = ASSUME_FALSE`, `NO_NARRATED_VICTORY`, pre-locked `0.55–0.75` prior bets, strict `AND` vs. prospective `k-of-n` gate combiners, and publishing `0/6` negative outcomes publicly.
- **Verifier scope:** Packaging a Python 3.10+ standard-library-only offline artifact verifier rather than an online GPU runner or external dependency stack.
- **Privacy and redaction policy:** Stripping PNG text chunks, scrubbing internal hostnames/handles/ticket prefixes in public seal mirrors (`seals/`), and applying `GPU_UUID_REDACTED_ONLY` redactions (`evidence/PROVENANCE_AND_REDACTION_MANIFEST.json`).
- **Open prior-art call:** Inviting outside counterexamples and pointers to earlier work via NULSPEC open questions and the Minimal Viable Corpus v1.1 link below.

---

## 1-Command Offline Verification (Zero External Dependencies)

Requires Python 3.10+ standard library only:

```bash
python3 -B verify_paper_claims.py
python3 -B -m unittest discover -s tests -p "test_*.py"
```

What `verify_paper_claims.py` checks directly against the bundled files on disk:
- Full `SHA256SUMS.txt` integrity across all `53` hashed tracked files listed in `SHA256SUMS.txt` (every tracked file except `SHA256SUMS.txt` itself).
- Zero PNG text metadata chunks (`tEXt` / `zTXt` / `iTXt`) across all `5` figures.
- All `12` pre-unseal SHA-256 chain digests (`seals/PRE_UNSEAL_SEAL_CHAIN_DIGESTS.json`) and valid JSON + mirror SHA-256 match on every public seal mirror.
- Exact pre-locked Shannon surprisal (`6.4035` bits across 4 GPU bets; `10.1405` bits across all 6), prior entropy, miscalibration tax, Brier scores (`0.4444` / `0.4717`), and summed 4-study GPU NVML kJ / kJ-per-bit totals (`1,508.1` kJ, `416.7` / `561.6` kJ/bit, `17.9` vs `545.0` kJ/bit = `30.5x`).
- **Study 1336 (`F13`):** Parses all `2,400` rows of `evidence/study_1336_mtp_lazy_ple/localmaxxing_1336_eval_records.jsonl`, checks `1.4382x` mean speedup in `localmaxxing_1336_results.json`, and sums held-out NVML Joules (`-16.0%` to `-20.3%` net Joules/solve is derived from `localmaxxing_1336_results.json` and reported in the paper, not separately asserted by the script).
- **Study 1339 (`F15`):** Parses all `280` live evaluation records + `20` calibration records in `evidence/study_1339_loop4hc_nvml/results_1339.json`, checks NVML energy conservation (`<= 1e-4` verifier threshold; `<= 1e-5` measured error reported in the paper), recomputes the `1.91%` whole-arm energy cut, and checks the `"82.4%"` re-prefill tax erasure paper token.
- **Study 1341 (`F17`):** Checks all `3` RTX 4090 specimens (`Lyra-326M` `46.029%` weight-only curl matching Tesla V100 `46.03%`; `SmolLM2-360M` head `0.4929x` and `Pythia-410M` mid `0.4819x` `< 0.50x`) + NVML conservation (`<= 1e-4` verifier threshold; `<= 1e-5` measured).
- **Study 1334b (`F18`):** Parses all `640` raw records (`320` fresh blind + `320` replication) in `evidence/study_1334b_blind_diad/results_raw_1334b.json`, checks `98` correct baseline replication against `results_1334.json` (full `98/146/76` split and `p = 0.008991` / `239/320` escalation are recorded in `results_1334b.json` and the paper), checks `+8.50` NetScore delta, `13.41%` blind false-agree, `1.6494x` NVML cost, and the `"74.69%"` paper token.
- **Study 1345 (`F19` & `F20`):** Queries `evidence/study_1345_one_bit_oracle_rooms/burn_ledger_f19_f20.sqlite` directly via `sqlite3` checking `BURNED_FOREVER` + `ROOM_STAY` on both rooms, and checks Stage-1 and post-burn Stage-2 numbers (`2.35%`, `n_unique = 1`, `-86.68%`, `+78.35` kurtosis, `KW p = 0.239`, `Spearman -0.0279`, `-82.95%` RMS drop).
- **Closed-lock baselines (`Study 1301`, `Study 1314`, `Study 1338b`):** Validates SHA-256 hashes, JSON parseability of the three bundled baseline files, and the `"0.0023 J/check"` paper token (`0/48` closed escapes, `0.0023 J/check`, and `30,149/30,149` Merkle integrity are reported in those bundled baseline artifacts and the paper, not recomputed by `verify_paper_claims.py`).
- **Adversarial lie-canary (`tests/test_verify_paper_claims.py`):** Tests two targeted tamper cases (`1.6494x` -> `1.2000x` in `PAPER_CONSERVATION_OF_VERIFICATION_WORK.md`, and `82567.2` -> `10000.0` in `results_1339.json`) and asserts `verify_paper_claims.py` exits non-zero.

---

## Upfront Summary

**Six pre-locked empirical falsifications (`0/6` passed, `10.1405` bits surprisal, mean Brier `0.4717`), raw record-level GPU & SQLite verification logs, formalized post-unseal statements (`S_25`–`S_29`) + hostile counterexamples (`F100`–`F108`), and a zero-dependency offline claim verifier.**

Headline metrics, SHA-256 hashes, record counts, NVML totals, SQLite burn tickets, seal digests, and 33 exact tokens in [PAPER_CONSERVATION_OF_VERIFICATION_WORK.md](PAPER_CONSERVATION_OF_VERIFICATION_WORK.md) are checked programmatically against the raw JSON, JSONL, SQLite, and pre-registration artifacts bundled in `evidence/` and `seals/`.

![Prompt Constitutions vs Out-of-Weights Exact Locks and Honest Non-Zero Residuals](figures/fig_prompt_is_not_a_constitution.png)

| Artifact | Purpose |
|---|---|
| [PAPER_CONSERVATION_OF_VERIFICATION_WORK.md](PAPER_CONSERVATION_OF_VERIFICATION_WORK.md) | Complete minimally viable, human-readable paper |
| [FORMALIZED_CONSERVATION_STATEMENTS_AND_FALSIES.json](FORMALIZED_CONSERVATION_STATEMENTS_AND_FALSIES.json) | Formalized post-unseal statements (`S_25`–`S_29`) + hostile counterexamples (`F100`–`F108`) |
| [verify_paper_claims.py](verify_paper_claims.py) | Zero-dependency offline verifier checking SHA-256 sums, seals, PNG metadata, raw record counts, SQLite burn tickets, NVML totals, and headline summary metrics |
| [seals/PRE_UNSEAL_SEAL_CHAIN_DIGESTS.json](seals/PRE_UNSEAL_SEAL_CHAIN_DIGESTS.json) | Original pre-unseal SHA-256 digests + privacy-scrubbed public mirrors of all 12 pre-unseal specifications |
| [evidence/PROVENANCE_AND_REDACTION_MANIFEST.json](evidence/PROVENANCE_AND_REDACTION_MANIFEST.json) | Source-to-repo SHA-256 provenance log documenting exact byte-identical files and `GPU_UUID_REDACTED_ONLY` scrubs |

**Epistemic boundary:** Passing every automated verification check tests only the scripted internal arithmetic, file integrity, and bundled artifact invariants above (`certifies_zero_unknowns = false`).

---

*Open frontier questions & prior-art calls: [nulspec.com/questions](https://nulspec.com/questions/) · Minimal Viable Corpus v1.1 (`btih:6bb952396faccd6d30d9b3e5b76d51b30582cc0b`) — pointers to earlier work or concrete counterexamples are welcome.*
