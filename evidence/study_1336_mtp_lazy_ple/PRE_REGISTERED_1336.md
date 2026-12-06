# Pre-Registered Protocol: Apples-to-Apples LocalMaxxing MTP and Host-Mmapped Lazy-PLE Benchmark on Qwen4-35B-A3B

- **Protocol Version:** `atlas-localmaxxing-mtp-lazyple-1336-v1`
- **Fuse Binding:** `F13_1336_LOCALMAXXING_APPLES_TO_APPLES_MTP_LAZYPLE`
- **Scope Label:** `LIVE_V100_CAUSAL_2X2_MTP_LAZYPLE_AND_ATLAS_VS_UNSLOTH_PARETO`
- **`certifies_zero_unknowns`:** `false`
- **`absence_of_alarm_is_not_proof_of_completeness`:** `true`
- **Epistemic Prior (`ASSUME_FALSE`):** Assume enabling built-in multi-token prediction (`MTP=ON`, `--spec-type draft-mtp`) and host-mmapped `--lazy-mode on` per-layer embeddings (PLE) on `Qwen4-35B-A3B` fails to deliver `>= 1.25x` decode speedup over `MTP=OFF` on a solo `Tesla V100-PCIE-32GB` (`sm_70`), OR degrades greedy held-out accuracy by `> 1.0 pp`. Assume `Atlas3D` trails `Unsloth Dynamic v3.1` across speed, energy efficiency, and fidelity until measured otherwise under identical hardware, identical pinned inference engine, and identical prompts. Report every win, tie, and loss verbatim.

---

## 1. Causal Question and Background

A prior approved single-tenant `RTX 3090` LocalMaxxing submission for `Atlas-IQ3_M` measured `94.31 tok/s` decode on `reasoning-v1` with `MTP=OFF` and split CPU-PLE offload (`--no-host -lm dio -lzm on -ot per_layer_token_embd=CPU`), whereas a community `RTX 3090` LocalMaxxing submission for `unsloth/Qwen4-35B-A3B-GGUF` (`UD-IQ4_XS`) measured `194.99 tok/s` (`reasoning-v1`) and `201.96 tok/s` (`code-v1`) with built-in `MTP=ON` (`--spec-type draft-mtp --spec-draft-n-max 2`), host-mmapped `--lazy-mode on` PLE, and local CUDA kernel patches (`pi2 v7g`).

This experiment isolates the exact causal factors on a single solo `Tesla V100-PCIE-32GB` (`sm_70`, `32 GiB` VRAM, `456 GiB` host RAM) using one pinned upstream `ggml-org/llama.cpp` build (`0a069810e605f3d5486bfea489164dba46647614`, which includes the upstream `qwen4exp` MTP hidden-input RMSNorm width fix PR 33778 and fused `eh_proj` PR 33702).

---

## 2. Matched Quantization Pairs and Neutral Logit Reference

All models derive from `Qwen/Qwen4-35B-A3B` (`Apache-2.0`, `40` trunk layers + `1` built-in `blk.40` MTP layer = `911` trunk tensors + `1` `per_layer_token_embd.weight` PLE tensor):

1. **Atlas Zero-INT2 (`Atlas3D/Qwen4-35B-A3B-GGUF@364cefbcbcd936dd11e6f1edf82158ad7399d207`, split `PLE-IQ4_NL` `10.73 GiB`, `0` INT2 MoE tensors):**
   - `Atlas-IQ3_M`: `16.31 GiB` trunk + `10.73 GiB` PLE = `27.04 GiB` (`sha256: b300fdbcdd973f0b6cc809e6efa23e99a4ce5e29a3d7e7d972355bbfecf30207`)
   - `Atlas-Q3_K_M`: `17.57 GiB` trunk + `10.73 GiB` PLE = `28.30 GiB` (`sha256: e80510746fce1ff35155c5229e3533e3d61e850e7a8911274c94684726691792`)
   - `Atlas-Q4_K_M`: `21.58 GiB` trunk + `10.73 GiB` PLE = `32.31 GiB` (`sha256: 11d7ca3e5657e031bdc4648aab672a4e9ad832602af9544819e32975befe0a7c`)
   - Shared `PLE-IQ4_NL`: `10.73 GiB` (`sha256: e9bec766a09209ccc5d127329470c8fed8767188cf427302f589d0482389e085`)
2. **Unsloth Dynamic v3.1 (`unsloth/Qwen4-35B-A3B-GGUF@85a51187d937d87d799be9a10fa30732ee31432c`, 2-shard split `10.73 GiB` PLE shard 2):**
   - `Unsloth-UD-Q2_K_XL`: `15.05 GiB` trunk + `10.73 GiB` PLE = `25.78 GiB` (`sha256: 3f2281d1735242bfc7d44d28f151e54a3b3d963c2796b320a2621eca7ef0f75a`)
   - `Unsloth-UD-IQ3_S`: `17.03 GiB` trunk + `10.73 GiB` PLE = `27.76 GiB` (`sha256: 63ad2e3c3a7c34cc35d68f94e57a9de3b809831f869510fc2a31663874f21f74`)
   - `Unsloth-UD-IQ4_XS`: `19.11 GiB` trunk + `10.73 GiB` PLE = `29.84 GiB` (`sha256: 513d029c8c267ee07c9d6742dd9958629bb73d4046604524ce3a6734b813120c`)
   - Shared Unsloth shard-2 PLE (hardlinked once, zero duplicate disk bytes): `10.73 GiB` (`sha256: 419b93856e79a6f2338160d98d3b6b75042c57786af92c3010405b7b808dc4b4`)
3. **Provider-Neutral Uniform `Q8_0` Reference (KLD Anchor Only):**
   - `unsloth/Qwen4-35B-A3B-GGUF` uniform `Q8_0` (`35.61 GiB` trunk `sha256: f39d3693...` + `20.27 GiB` `Q8_0` PLE `sha256: 537fac73...`; zero Dynamic-v3.1 mixed-bit heuristics, zero Atlas imatrix). Executed with `llama-perplexity --save-all-logits` (`-ngl 32`, `8` trunk layers + `Q8_0` PLE in host RAM) to produce a provider-neutral logit anchor.

---

## 3. Experimental Matrix and Telemetry Protocol

### 3.1 Read-Only GGUF Header & Dtype Audit
Parse every GGUF trunk and PLE shard header without mutating files, recording exact `n_tensors`, `nextn_predict_layers`, `blk.40.*` MTP tensor dtypes/bytes, exact INT2/sub-3-bit MoE tensor counts, and `per_layer_token_embd.weight` dtype/bytes.

### 3.2 Provider-Neutral KLD, Top-1% Agreement, and Held-Out Perplexity
Run `llama-perplexity` on pinned `data/wikitext2_test_raw.txt` (`sha256: aca2f46735043bcfd0a44eca981d04627b9cdf74c4c9a04bf0856d04066f58fc`, `--chunks 40`, `n_ctx = 512`, `~20,480` scored tokens) with `-ngl 999 -fa on -ot per_layer_token_embd=CPU` (`--ple` for Atlas, native 2-shard for Unsloth), computing Mean KLD (nats) ± SE, p95/p99 KLD, Top-1% exact argmax agreement ± SE against the uniform `Q8_0` reference logits, and reference-free held-out PPL ± SE.

### 3.3 2×2 Causal Factorial Speed, MTP Acceptance, and 20 Hz NVML Energy
Fixed server parameters across all cells: `-ngl 999 -fa on --jinja -c 4096 -np 1 -kvu -ctk q8_0 -ctv q8_0 --cache-ram 0 --no-cache-idle-slots --ctx-checkpoints 0 --no-cache-prompt --cache-reuse 0 --fit off --no-context-shift --reasoning off --reasoning-effort off --reasoning-budget 0`, greedy decoding (`temperature = 0.0`, `top_k = 1`, `max_tokens = 512`).

Prompts tested verbatim:
- `reasoning-v1` (`sha256: 9000edaadb16fc77ab78b39917245a03d4d7585c3ba770cb045a47a0e0683445`)
- `code-v1` (`sha256: a737db738bd4e37881d1737f8dc51cae0295eff9ece6551d39826ce8ed43a690`)

For each `(quant, cell, prompt)`, run `1` cold warm-up pass (`rep-0`, recorded explicitly to isolate cold page-fault latency) followed by `3` timed steady-state reps (`rep-1`, `rep-2`, `rep-3`), each prefixed with a fresh `[LocalMaxxing cache-bust nonce: <32-hex>]`. Primary speed metric is median-of-3 (`rep-1..3`).

Four factorial cells across all `6` quants:
1. `C0_OFF_EAGER`: `MTP=OFF` + `-lm dio -lzm off -ot per_layer_token_embd=CPU`
2. `C1_OFF_LAZY`: `MTP=OFF` + `-lm mmap -lzm on`
3. `C2_ON_EAGER`: `MTP=ON` (`--spec-type draft-mtp --spec-draft-n-max 2 --spec-draft-n-ubatch 16 --spec-draft-type-k q8_0 --spec-draft-type-v q8_0`) + `-lm dio -lzm off -ot per_layer_token_embd=CPU`
4. `C3_ON_LAZY`: `MTP=ON` (`--spec-type draft-mtp --spec-draft-n-max 2 --spec-draft-n-ubatch 16 --spec-draft-type-k q8_0 --spec-draft-type-v q8_0`) + `-lm mmap -lzm on`

Two targeted bridge ablations:
- `B0_PRIOR_3090_FLAGS` (on `Atlas-IQ3_M`): `MTP=OFF` + `--no-host -lm dio -lzm on -ot per_layer_token_embd=CPU` (exact prior 3090 LocalMaxxing flag set on V100).
- `B1_ON_LAZY_NMAX3` (on `Atlas-IQ3_M` and `Unsloth-UD-IQ4_XS`): `C3_ON_LAZY` with `--spec-draft-n-max 3` to measure draft-depth sensitivity.

Live `>= 20 Hz` `libnvidia-ml.so.1` power (W) and VRAM (MiB) monitoring records cold idle baseline (`5 s`), gross and net-above-idle `Joules / token`, peak VRAM (GiB), peak server RSS (MiB), `draft_n`, `draft_n_accepted`, and exact MTP acceptance rate `draft_n_accepted / draft_n`.

### 3.4 Held-Out Deterministic Accuracy (`N = 200`) and Greedy MTP Equivalence
Evaluate all `6` quants on pinned `data/heldout_eval_200.jsonl` (`sha256: a0857f846f160b7d175ab8508c81636417b5a517aed3c7472543650144327bf1`; `100` `GSM8K` test items + `100` `ARC-Challenge` test items, `temperature = 0.0`, `top_k = 1`, `--reasoning off`, `max_tokens = 256`, `batchSize = 1`) under **both** `C1_OFF_LAZY` (`MTP=OFF`) and `C3_ON_LAZY` (`MTP=ON`), recording deterministic accuracy (with 95% Wilson CIs), exact `MTP=ON` minus `MTP=OFF` accuracy delta, exact completion string-match rate, exact two-sided McNemar p-values, and live 20 Hz NVML gross & net `Joules / solve`.

---

## 4. Pre-Registered Verdict Gates (`G1`–`G5`)

- **`G1` (MTP + Lazy-PLE Speedup — Fuse `F13` Primary Gate):** Across the four primary fuse quants (`Atlas-IQ3_M`, `Atlas-Q3_K_M`, `Unsloth-UD-Q2_K_XL`, `Unsloth-UD-IQ3_S`), compute warm median decode speedup `C3_ON_LAZY / C0_OFF_EAGER` (and pure MTP ratio `C3_ON_LAZY / C1_OFF_LAZY`) averaged across `reasoning-v1` and `code-v1`:
  - `RATCHET_PASS`: mean primary-quant speedup `>= 1.50x` (and every primary quant `>= 1.25x`).
  - `PARTIAL_MODEST`: mean primary-quant speedup in `[1.25x, 1.50x)`.
  - `COLLAPSE_FLAT`: mean primary-quant speedup `< 1.25x`.
- **`G2` (Greedy Accuracy Preservation Under `MTP=ON`):** On all `6` quants over `N = 200` held-out items, `acc(C3_ON_LAZY) - acc(C1_OFF_LAZY) >= -1.0 pp`. Any quant dropping `> 1.0 pp` triggers `COLLAPSE_FLAT`.
- **`G3` (Causal Gap Attribution):** Decompose the `C0_OFF_EAGER` (and `B0_PRIOR_3090_FLAGS`) to `C3_ON_LAZY` speedup multiplicatively into `--lazy-mode on` PLE factor (`C1 / C0`) and `MTP=ON` factor (`C3 / C1`), explicitly separating upstream engine speedup from cross-GPU (`V100` vs. `RTX 3090`) and local-CUDA-patch differences.
- **`G4` (Honest Atlas vs. Unsloth Pareto Comparison):** Report all three size-matched pairs (`Unsloth-UD-Q2_K_XL` vs. `Atlas-IQ3_M`, `Unsloth-UD-IQ3_S` vs. `Atlas-Q3_K_M`, `Unsloth-UD-IQ4_XS` vs. `Atlas-Q4_K_M`) across speed (`tok/s`), MTP acceptance rate, energy (`J/tok`, `J/solve`), fidelity (neutral-`Q8_0` KLD, Top-1%, PPL), and `N = 200` accuracy, labeling every axis where Atlas wins, ties, or loses.
- **`G5` (Verification & Artifact Hygiene):** `ops_censored = 0`, NVML sampling `>= 20 Hz`, `>= 95.0%` strict zero-pragma test coverage over all Python modules, `300-DPI` 4-panel PNG with `0` bbox/tick/spine/data overlaps and `0` PNG text chunks, `DESLOP_LINT_PASS`, `HYGIENE_OK`, `0 B` temporary leftovers, and `SHA256SUMS.txt` seal with all pre-execution locked files untouched.
