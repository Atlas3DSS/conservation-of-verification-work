# Study 1345 Stage-1 Report: Sealed 1-Bit Oracle Rooms (Fuses F19 and F20)

- **Seal ID:** `SEALED_1BIT_ORACLE_FUSES_F19_F20_20261205` (`sha256: b396c6b840c008545187a793720bb1b2f2e5ec8097d1e67733a8c56dbf18807b`)
- **Pre-Execution Lock (UTC):** `2026-12-06T01:14:23Z` (`4/4` sealed Python files verified unchanged post-run)
- **Stage-1 Execution (UTC):** `2026-12-06T01:14:26Z` (`certifies_zero_unknowns = false`, `epistemic_prior = ASSUME_FALSE`)
- **Output Channel Capacity:** `1.0 bit` per fuse (Stage-1 contains strictly binary verdicts; full diagnostics remain locked in `STAGE2_BURNED_AUTOPSY_LOCKED.json` at mode `0444`)

## 1. Stage-1 Binary Verdicts

| Fuse ID | Upstream Integrity | Synthetic Canaries | SQLite CAS State | Stage-1 Verdict |
|---|---|---|---|---|
| `F19_1344_MEMECOIN_ATTN_SYBIL_1BIT_ROOM` | `SHA256SUMS` verified | `3/3 PASS` | `BURNED_FOREVER` | **`ROOM_STAY`** |
| `F20_1343_ASTRO_CALIBRATION_REDNOISE_1BIT_ROOM` | `SHA256SUMS` verified | `3/3 PASS` | `BURNED_FOREVER` | **`ROOM_STAY`** |

## 2. Protocol Invariants Verified

1. **Upstream vault integrity (Patch 4):** Verified both `SHA256SUMS.txt` manifest digests (`ee3e0baeaac19fe36940726875671b34bf49c0e248177b08b1c1a39b94a2e8d9` for F19, `044fd9c98c7aba3d1c913065d7e7a0b69e431b653ba87d9872a80bbc210e50f5` for F20) and every member file digest prior to evaluation. Both vaults remain read-only and unmodified.
2. **Synthetic-only pre-flight canaries (Patch 2):** Executed all three synthetic in-memory canaries (`not_pass_synthetic_lie`, `pass_synthetic_truth`, `schema_parse_ok`) on the exact gate functions for both fuses before reading any real vault byte (`3/3 PASS` each).
3. **Unconditional execution and 1-shot SQLite CAS burn (Patches 1 and 2):** Committed `ARMED -> BURNED_FOREVER` inside a `BEGIN IMMEDIATE` transaction in `burn_ledger_f19_f20.sqlite` (`sha256: 471ee14a526cd9a2e41c408ae61775e92745faf5e3c9a824de5537f180f290cf`) strictly prior to reading real vault bytes, then evaluated all three sub-gates per fuse unconditionally with zero short-circuiting.
4. **Two-stage containment (Patch 3):** `STAGE1_1BIT_VERDICTS_ONLY.json` passed programmatic containment verification (zero diagnostic numbers, p-values, counts, sub-gate booleans, or timings). `STAGE2_BURNED_AUTOPSY_LOCKED.json` was written once and locked read-only (`chmod 0444`) for post-Stage-1 scoring review only.
5. **Code verification:** Fresh-subprocess pragma-free zero-mock coverage (`test_and_coverage_1345.json`) verified `99.48%` combined coverage (`oracle_cas_1345.py`: `100.00%`, `oracle_gates_1345.py`: `99.20%`, `run_oracle_1345.py`: `100.00%`, `0` AST mocks, `ZERO_PRAGMA_OK`), using temporary synthetic vaults exclusively during testing.
