# Pre-Registered Protocol: Study 1341 (Fuse F17)

**Title:** Lyra Twin-Candle Zero-Point Replication Across Independent Small Clean Architectures  
**Fuse ID:** `F17_1341_LYRA_TWIN_CANDLE_ZERO_POINT`  
**Prior:** `ASSUME_FALSE`  
**Scope Notice:** `certifies_zero_unknowns: false`

## 1. Falsifiable Hypothesis

The zero-point geometric, spectral, localization, and energy calibration properties measured on the `Lyra-326M-Instruct` standard candle in Study 1333 are architecture-general properties of clean small pretrained transformers rather than artifacts of a single codebase or pretraining corpus. Evaluated sequentially on the exact same RTX 4090 (24 GiB VRAM) GPU and identical 32-prefix corpus, BOTH independent small clean pretrained twins (`HuggingFaceTB/SmolLM2-360M` and `EleutherAI/pythia-410m-deduped`) simultaneously satisfy all four zero-point calibration gates (`G1..G4`) relative to `luka0x12/Lyra-326M-Instruct`.

## 2. Locked Specimens, Corpus, and Measurement Protocol

### 2.1 Pinned Specimens (Ephemeral Staging, 0 B Retained on Exit)

1. **Reference Candle:** `luka0x12/Lyra-326M-Instruct` (revision `8ba2e2121d517fde3a654158fd7dacfacc77229f`, `326M` params, `d = 1024`, `RMSNorm + SwiGLU`, temporary zero-mutation FP32-upcast `RMSNorm` hooks during mid-layer autograd to prevent FP16/BF16 variance overflow).
2. **Independent Twin 1:** `HuggingFaceTB/SmolLM2-360M` (revision `f8027fd0eaeea54caa13c31d31b9fdc459c38b49`, `360M` params, `d = 960`, `32` layers, `15:5` GQA, `RMSNorm + SwiGLU`, FineWeb-Edu).
3. **Independent Twin 2:** `EleutherAI/pythia-410m-deduped` (revision `c4fc8d586d62df497f1f9b69d66d3ca419992d3e`, `405M` params, `d = 1024`, `24` layers, `16` heads, `LayerNorm + GELU + parallel residual`, The Pile, interleaved `[n_heads, 3, head_size, d]` `query_key_value` unpacking).

### 2.2 Corpus, Hardware, and Telemetry Conventions

- **Corpus:** Identical 32-prompt deterministic corpus (`16` `factual_structured` + `16` `reasoning_boundary`) matching exact Study 1333 SHA-256 fingerprint `725bb3323bb490da9e29dd454d3d31ba5a8e90af218bc693d1d039e39664a42d`.
- **Hardware & Precision:** Single RTX 4090 (24 GiB VRAM) in native `bfloat16`, deterministic seed `1341`, `max_new_tokens = 32`, `top_k = 16`, `n_iso_dirs = 8`, `n_mid_iso_dirs = 4`, `hvp_iters = 10`, `n_det_per_class = 25`.
- **NVML Energy Metering:** Deadline-paced `25 Hz` real NVML polling (`libnvidia-ml.so.1`) targeting `>= 15.0 Hz` effective sampling with `0` transient errors, `3.0 s` cold idle calibration, post-window wait, exact two-sided linear endpoint trapezoidal integration, and strict raw GPU UUID redaction (`gpu_uuid_redacted: true`).
- **Integrity:** Chunked pre- vs post-evaluation weight SHA-256 equality (`0` mutations), toggle-OFF no-op hook identity (`0` uint16 diffs, `0.0` FP64 KLD), and unconditional deletion of all downloaded weights on exit (`ephemeral_weights_retained_bytes = 0`).

## 3. Pre-Registered Gates and Anti-Psyop Settlement Rules

### 3.1 Four Zero-Point Gates (Conjunctive AND Across BOTH Twins for UP)

- **`G1_HELMHOLTZ_CURL`:** Mean real `W_Q^T W_K` skew-symmetric Frobenius curl energy in `[35%, 55%]` AND 3-channel Helmholtz+Merkle break catch `>= 95%` vs scalar `<= 35%` with clean-hum FP `<= 1%`.
- **`G2_RADIAL_INVARIANCE`:** `+16 ||h||` radial perturbation causes `0.0%` argmax flips AND max logit drift `<= 0.05`.
- **`G3_WIDTH_NORM_ANISOTROPY_PARITY`:** Width-normalized median break anisotropy (`median(aniso) / sqrt(d)`) at BOTH head AND mid-layer falls within `[0.67x, 1.50x]` of `Lyra-326M-Instruct` on the same RTX 4090.
- **`G4_HP1_VS_STOPPING_AND_ENERGY`:** Zero-decode `H(p1)` AUROC beats stopping-energy AUROC by `>= +0.05` on top-25% `stiffness_rel`; per-token net NVML Joules falls within `[0.50x, 2.00x]` of `Lyra-326M-Instruct`; arm NVML rate `>= 15.0 Hz` with `0` transient errors; pre/post weight SHA-256 identical and toggle-OFF bitwise exact on all 3 specimens.

### 3.2 Settlement Logic (Conjunctive AND for UP / Disjunctive OR for COLLAPSE_FLAT)

- **`UP_RATCHET_CANDIDATE` (`primary_binary_outcome: UP`):** ALL four gates (`G1..G4`) pass on BOTH `SmolLM2-360M` AND `pythia-410m-deduped` AND reference candle integrity/NVML passes, with zero collapse triggers.
- **`COLLAPSE_FLAT` (`primary_binary_outcome: NOT_UP_HOLD_OR_COLLAPSE`):** EITHER twin has Helmholtz curl outside `[25%, 65%]`, OR `> 0%` radial argmax flips, OR width-normalized median anisotropy (head or mid) outside `[0.50x, 2.00x]` of `Lyra-326M-Instruct`, OR stopping-energy AUROC strictly exceeds `H(p1)` AUROC, OR any specimen fails NVML/weight/toggle-OFF integrity.
- **`HOLD_PARTIAL` (`primary_binary_outcome: NOT_UP_HOLD_OR_COLLAPSE`):** Neither full conjunctive UP nor hard collapse boundary triggered.

## 4. Integrity Commitments

- Protocol and source hashes are frozen in `PRE_EXECUTION_CODE_SHA256.txt`, `PRE_REGISTERED_1341.md.sha256`, and `LOCK_TIME_1341.txt` strictly prior to GPU execution.
- `REPORT_1341.md` and `fig_lyra_twin_candle_1341.png` are generated 100% from `results_1341.json` with automated numeric parity, `pad = 0.0` overlap auditing, zero PNG metadata chunks, and byte-exact reproducibility.
- Zero local host aliases, zero private paths, zero raw GPU UUIDs, zero coverage pragmas, and zero mock objects appear in the deliverable directory.
