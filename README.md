# Conservation of Verification Work

**Six pre-locked empirical falsifications (`0/6` passed, `10.1405` bits surprisal, mean Brier `0.4717`), raw record-level GPU & SQLite verification logs, formalized post-unseal statements (`S_25`–`S_29`) + hostile counterexamples (`F100`–`F108`), and a zero-dependency offline claim verifier.**

Every number in [PAPER_CONSERVATION_OF_VERIFICATION_WORK.md](PAPER_CONSERVATION_OF_VERIFICATION_WORK.md) is checked programmatically against the raw JSON, JSONL, SQLite, and pre-registration artifacts bundled in `evidence/` and `seals/`.

---

## 1-Command Offline Verification (Zero External Dependencies)

Requires Python 3.10+ standard library only:

```bash
python3 -B verify_paper_claims.py
python3 -B -m unittest discover -s tests -p "test_*.py"
```

What `verify_paper_claims.py` recomputes directly from raw logs on disk:
- Full `SHA256SUMS.txt` integrity across every tracked file in this repository.
- Zero PNG text metadata chunks (`tEXt` / `zTXt` / `iTXt`) across all `5` figures.
- All `12` pre-unseal SHA-256 chain digests (`seals/PRE_UNSEAL_SEAL_CHAIN_DIGESTS.json`) and valid JSON on every public seal mirror.
- Exact pre-locked Shannon surprisal (`6.4035` bits across 4 GPU bets; `10.1405` bits across all 6) and Brier scores (`0.4444` / `0.4717`).
- **Study 1336 (`F13`):** Parses all `2,400` rows of `evidence/study_1336_mtp_lazy_ple/localmaxxing_1336_eval_records.jsonl` + checks `1.4382x` mean speedup and `-16.0%` to `-20.3%` net Joules/solve.
- **Study 1339 (`F15`):** Parses all `280` live evaluation records + `20` calibration records in `evidence/study_1339_loop4hc_nvml/results_1339.json`, checks NVML energy conservation (`<= 1e-5` relative error), and confirms `1.91%` energy cut (`82.4%` re-prefill tax erasure).
- **Study 1341 (`F17`):** Verifies all `3` RTX 4090 specimens (`Lyra-326M` `46.029%` weight-only curl matching V100 `46.03%`; `SmolLM2-360M` head `0.4929x` and `Pythia-410M` mid `0.4819x` `< 0.50x`) + NVML conservation (`<= 1e-5`).
- **Study 1334b (`F18`):** Parses all `640` raw records (`320` fresh blind + `320` replication) in `evidence/study_1334b_blind_diad/results_raw_1334b.json`, verifies bit-exact `98/146/76` replication against `results_1334.json`, `+8.50` NetScore (`p = 0.008991`), `13.41%` blind false-agree, `74.69%` (`239/320`) escalation, and `1.6494x` NVML cost.
- **Study 1345 (`F19` & `F20`):** Queries `evidence/study_1345_one_bit_oracle_rooms/burn_ledger_f19_f20.sqlite` directly via `sqlite3` confirming `BURNED_FOREVER` + `ROOM_STAY` on both rooms, and verifies Stage-1 and post-burn Stage-2 numbers (`2.35%`, `n_unique = 1`, `-86.68%`, `+78.35` kurtosis, `KW p = 0.239`, `Spearman -0.0279`, `-82.95%` RMS drop).
- **Closed-lock baselines (`Study 1301`, `Study 1314`, `Study 1338b`):** Confirms `0/48` closed escapes, `0.0023 J/check`, and `30,149/30,149` Merkle integrity.
- **Adversarial lie-canary (`tests/test_verify_paper_claims.py`):** Verifies that tampering a single number in the paper or raw JSON causes `verify_paper_claims.py` to exit non-zero.

---

## Upfront Summary

![Prompt Constitutions vs Out-of-Weights Exact Locks and Honest Non-Zero Residuals](figures/fig_prompt_is_not_a_constitution.png)

| Artifact | Purpose |
|---|---|
| [PAPER_CONSERVATION_OF_VERIFICATION_WORK.md](PAPER_CONSERVATION_OF_VERIFICATION_WORK.md) | Complete minimally viable, human-readable paper |
| [FORMALIZED_CONSERVATION_STATEMENTS_AND_FALSIES.json](FORMALIZED_CONSERVATION_STATEMENTS_AND_FALSIES.json) | Formalized post-unseal statements (`S_25`–`S_29`) + hostile counterexamples (`F100`–`F108`) |
| [verify_paper_claims.py](verify_paper_claims.py) | Zero-dependency offline verifier recomputing all metrics directly from raw logs |
| [seals/PRE_UNSEAL_SEAL_CHAIN_DIGESTS.json](seals/PRE_UNSEAL_SEAL_CHAIN_DIGESTS.json) | Original pre-unseal SHA-256 digests + privacy-scrubbed public mirrors of all 12 pre-unseal specifications |
| [evidence/PROVENANCE_AND_REDACTION_MANIFEST.json](evidence/PROVENANCE_AND_REDACTION_MANIFEST.json) | Source-to-repo SHA-256 provenance log documenting exact byte-identical files and `GPU_UUID_REDACTED_ONLY` scrubs |

**Epistemic boundary:** Passing every automated verification check confirms internal arithmetic, file integrity, and measured experimental boundaries only (`certifies_zero_unknowns = false`).

---

*Open frontier questions & prior-art calls: [nulspec.com/questions](https://nulspec.com/questions/) · Minimal Viable Corpus v1.1 (`btih:6bb952396faccd6d30d9b3e5b76d51b30582cc0b`) — pointers to earlier work or concrete counterexamples are welcome.*
