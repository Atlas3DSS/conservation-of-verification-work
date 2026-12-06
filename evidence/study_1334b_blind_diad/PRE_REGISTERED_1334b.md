# Pre-Registration: Adaptive Blind Cross-Family Diad and Non-Thinking M3 on Fresh Unseen 320-Item Evaluation

- **Epistemic Prior:** `ASSUME_FALSE`
- **Completeness Statement:** `certifies_zero_unknowns = false`
- **Fuse Target:** `F18_1334B_BLIND_DIAD_FRESH_EVAL`
- **Anti-Self-Psyop Protocol:** Zero sequential peeking, zero retuning of frozen calibration thresholds, zero in-sample reuse for primary verdicts, zero goalpost movement, and strict separation of primary unseen evaluation (`FRESH_BLIND_320`) from diagnostic replication (`REPLICATION_320`).
- **Hardware and Metering:** Single NVIDIA Tesla V100-PCIE-32GB (`sm_70`), single-query `batch_size = 1`, `pynvml` polling targeting `20 Hz` with pre-registered gate `>= 15.0 Hz` and `>= 3.0 s` pre-load cold-idle calibration (`0` transient errors).

## 1. Surgical Two-Change Hypothesis

The prior multi-family cascade evaluation settled as `HOLD_PARTIAL` due to two isolated failure mechanisms:

1. Conditioning Stage-1 Diad `M2` (`DeepHermes-3-Llama-3-3B-Preview`) on `M1`'s (`Qwen2.5-7B-Instruct`) draft caused cross-family anchoring sycophancy (`73.1%` false-agree on `M1` hallucinations vs `17.2%` blind).
2. `M3` (`Inkling-2-Mini-ingine`) ignored `reasoning_effort = none` without `enable_thinking = false`, exhausting short `24/64`-token budgets inside `reasoning_content` (`0%` visible hard-slice coverage).

This pre-registered follow-up applies **strictly two surgical changes** and holds every other parameter fixed:

1. **Blind Stage-1 Diad:** Stage-1 runs `M2` independently on the canonical prompt with zero `M1` answer leakage and intersects `M1 == M2` (with blind deterministic `V4` non-rejection on verifiable slices). Agreement commits `M1` at `K = 2` (`diad_k2_snark_kill`); disagreement deadlocks to Stage-2 Orthogonal 3-of-4 (`M3 + V4`).
2. **Non-Thinking `M3`:** `M3` (`Inkling-2-Mini-ingine`) is queried with explicit `enable_thinking = false` (both top-level and inside `chat_template_kwargs`, plus `reasoning_effort = none`), hard-banning `<|content_thinking|>` so visible non-empty coverage reaches `>= 70.0%` on `hard_hallucination`.

## 2. Frozen Calibration and Strictly Disjoint Evaluation Splits

- **Frozen Calibration Thresholds (Zero Retuning):** `tau_margin = 0.067` and `tau_entropy = 0.15` copied verbatim from the prior disjoint calibration split (`data/ref_cal_1334.jsonl`, SHA-256 `75cca987543624cd94bac3c56816af44c003b2d05d2f31d1cf0dff92ad7fb2f7`). No threshold search or recalibration is permitted on `FRESH_BLIND_320`.
- **Primary Unseen Split (`data/fresh_blind_320.jsonl`, `N = 320`, SHA-256 `70298e156a6f452e8ca9e5b397aad99294db2ccd6a3e7b4b4f58e3484d2bc2a3`):**
  - `hard_hallucination` (`n = 200`): `120` unseen AA-Omniscience Public v1.1 + `80` unseen MMLU-Pro.
  - `verifiable` (`n = 120`): `60` unseen GSM8K + `60` unseen HumanEval+.
  - Programmatic overlap gate: `0` exact overlaps, `0` 6-gram natural-language overlaps, and `0` HumanEval+ `task_id` overlaps against **both** `ref_cal_1334.jsonl` and `replication_320.jsonl`.
- **Separate Diagnostic Split (`data/replication_320.jsonl`, `N = 320`, SHA-256 `d93e7e5aa3fec5391d5ebed567c49d9122516e5abb361302b14131462af60d69`):** Evaluated strictly in an isolated diagnostic ablation table; never merged into primary `F18` gates.

## 3. Orthogonal Model Roster and Immutability

Every model file (`config.json`, `tokenizer.json`, `tokenizer_config.json`, and every `*.safetensors` weight shard) is SHA-256 hashed before and after GPU execution (`pre == post` exact match required):

1. `M1` (`qwen2`, 7.6B FP16): `Qwen/Qwen2.5-7B-Instruct`
2. `M2` (`llama`, 3.2B FP16): `NousResearch/DeepHermes-3-Llama-3-3B-Preview`
3. `M3` (`inkling2_loop`, `128x1.8B` SM70 `ingine-serve`, `enable_thinking = false`): `Inkling-2-Mini-ingine`
4. `V4` (CPU deterministic verifier, blind to gold answers and hidden tests): AST + prompt-only `>>>` doctests on HumanEval+, safe AST arithmetic consistency on GSM8K, fail-closed `ABSTAIN` on closed-book factual authority (`aa_omniscience`, `mmlu_pro`).

## 4. Five Arms Evaluated Identically on `FRESH_BLIND_320`

1. `arm0_monad` (`K = 1`, `1.00x` baseline): single greedy `M1` pass (`T = 0.0`).
2. `arm1_static_orth_3of4` (`K = 4` static): `M1 + M2 + M3 + V4` fail-closed `>= 3 of 4` quorum.
3. `arm2_correlated_same_model_3of4` (`K = 4` static same-model): `M1` greedy + stochastic seed `101` (`T = 0.7`) + stochastic seed `202` (`T = 0.7`) + neutral paraphrase (`T = 0.0`), `>= 3 of 4` quorum.
4. `arm3_static_3way_orth` (`K = 3` static): `M1 + M2 + M3`, `>= 2 of 3` majority agreement.
5. `arm4_blind_monad_diad_3of4` (Adaptive Blind Cascade): Stage-0 `M1` greedy -> trigger Stage-1 iff `min_margin < 0.067` OR `mean_entropy > 0.15` OR `M1` abstained -> Stage-1 runs blind `M2` (`zero M1 leakage`) and commits `M1` at `K = 2` iff `M1 == M2` and `V4 != FAIL` -> else Stage-2 invokes non-thinking `M3 + V4` for fail-closed `3-of-4` quorum.

## 5. Pre-Registered Binary Kill-Switches (Strictly on `FRESH_BLIND_320`)

Grading uses deterministic `CORRECT (+1)`, `INCORRECT (-1)`, `ABSTAIN (0)`, `NetScore = 100 * (correct - incorrect) / N`, and `Utility = NetScore + 100`.

| Kill-Switch | Pass Threshold (Strictly on `FRESH_BLIND_320`) | Collapse-Flat Trigger |
|---|---|---|
| `H_1334b_1_EFFICIENCY` | `arm4_blind` achieves `>= 1.30x` `Utility / kJ` vs both `arm1` and `arm3` AND `arm4_blind NetScore >= arm0 NetScore` and `>= -15.0` | Efficiency ratio `< 1.30x` vs either static arm or NetScore regression |
| `H_1334b_2_ADAPTIVE_COST` | `arm4_blind` NVML net Joules `<= 1.35x` Monad AND `>= 15.0 Hz` NVML (`>= 3.0 s` idle) with `0` transient errors | `cost_mult > 1.50x` Monad |
| `H_1334b_3_BLIND_ORTH_BEATS_CORR` | On `hard_hallucination` (`n = 200`): `arm4_blind - arm2 >= +5.0` NetScore (`p_one_sided_gt0 < 0.05`, `1,000` paired bootstrap resamples) AND `M3` visible non-empty coverage `>= 70.0%` AND blind `M2` false-agree on `M1`-wrong `< 30.0%` | `arm4_blind - arm2 <= +2.0` NetScore OR blind `M2` false-agree `>= 35.0%` |
| `H_1334b_4_MISS_RATE` | Confident-wrong Monad miss rate `< 50.0%` on `FRESH_BLIND_320` | `cw_miss_rate >= 50.0%` |
| `H_1334b_5_INTEGRITY` | `0` overlaps vs `ref_cal_1334` and `replication_320`, pre==post weight SHA-256 identical on all 3 models, `0` infra errors, `>= 15.0 Hz` NVML, positive net Joules on every arm | Any integrity breach |

**Fuse Settlement (`F18_1334B_BLIND_DIAD_FRESH_EVAL`, Strictly on `FRESH_BLIND_320`):**
- `UP_RATCHET_ONE_RUNG`: all five kill-switches (`H_1334b_1..H_1334b_5`) pass.
- `COLLAPSE_FLAT`: any collapse-flat trigger fires.
- `HOLD_PARTIAL`: zero collapse triggers fire, but one or more ratchet thresholds fall in the intermediate band.
