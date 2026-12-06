# Pre-Registered Protocol: Loop4-HC v3.0 20 Hz NVML Energy Accounting and Selective H(p1) Entropy Gating on Qwen4-35B-A3B-FP8 (Study 1339)

**Fuse Binding:** `F15_1339_LOOP4HC_NVML_JOULES_AND_SELECTIVE_ENTROPY_GATE` (`PROSPECTIVE_FUSE_F15_1339.json`, SHA-256 `375d9c9f2b74df0e5540b160ccdf36a2372a4af596dee7e9d25d14ca0bf6fe08`)
**Prior:** `ASSUME_FALSE` | **Zero-Unknowns Certification:** `certifies_zero_unknowns = false`
**Attribution:** Evaluates the 34.82 MB Apache-2.0 zero-LoRA recurrent-depth adapter `0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B-FP8` (`loop4hc_v30_qwen4_35b_zero_lora_bf16.safetensors`, SHA-256 `4911eb3d5a60cf3180ec8a47d392547c050e84a1395c139c289a198360e8c151`) over untouched `Qwen/Qwen4-35B-A3B-FP8` base weights (Apache-2.0, zero base edits).

---

## 1. Hardware, Runtime, and Metering Contract

1. **Single-GPU Placement:** One 32 GiB `Tesla V100-PCIE-32GB` GPU (`sm_70`, native `FP16` dense compute with `torch.backends.cudnn.enabled = False` for depthwise conv1d safety), streaming cached `Qwen/Qwen4-35B-A3B-FP8` base weights read-only without re-downloading multi-GB weights.
2. **Hybrid FP8 MoE + CPU PLE Layout:** All dense, attention, Gated DeltaNet, hyper-connection, router, and shared-expert tensors plus `24` of `40` FP8 routed-expert layers (including all `16` looped core layers `L12..27` and prelude `L0..7`) reside in GPU VRAM (`~23.3 GiB` weights, leaving `> 8 GiB` headroom for 3-pass caches and chunked prefill); `16` unlooped FP8 expert layers (`L8..11`, `L28..39`) reside in pinned host RAM and transfer only the `top_k = 8` active experts per token; the `20.52 GB` FP8 Layer-2 3-gram PLE table resides in host RAM.
3. **20 Hz NVML Metering:** Continuous `ctypes` `libnvidia-ml.so.1` sampling at `20.0 Hz` with both-ends linear boundary interpolation, cold and warm idle power subtraction, zero transient errors, minimum arm effective sampling rate `>= 15.0 Hz`, and zero GPU UUID or hostname emission. Dimensionless energy is anchored in Units of Lyra using the audited Study 1333 `Tesla V100-PCIE-32GB` FP16 `Lyra-326M-Instruct` candle (`292.13 J` suite net, `0.5063 J/tok`).

---

## 2. Paired Arms and Disjoint Benchmark Splits

Four deterministic greedy (`temp = 0.0`) paired arms execute on the identical `70`-item held-out evaluation split (`seed = 1339`), strictly disjoint from a `20`-item calibration split (`4` per sub-slice):

- **Arm 0 (`stock_t1`):** Stock `T = 1` (`40` layer-evals/tok, sidecar bypassed; must pass `0` uint16 logit diff and `0.0` FP64 KLD vs untouched `Qwen4ExpForCausalLM`).
- **Arm 1 (`uniform_t3`):** Uniform `T = 3` (`L12..27` iterated `3x` across prompt and generation, `72` layer-evals/tok = `1.80x` depth, independent per-pass KV/GDN/QSA caches, exact FP32 `DepthAttnResWorkspaceEntry` and `DepthAttnResCrossPassMixer` at `L15, 19, 23, 27`).
- **Arm 2 (`prompt_split_t3`):** Prompt-Split `T = 3` (`T_prompt = 1 -> T_gen = 3`, cloning `L12..27` prompt caches cleanly from pass 0 into passes 1 and 2, matching zero-bridge prompt masking exactly).
- **Arm 3 (`selective_h_gate`):** Single-pass zero-decode `T = 1` prefill reads `(H(p1), top2_margin)` with zero prompt-label knowledge at test time. Threshold `(tau_H, tau_margin)` is fitted solely on the disjoint `20`-item calibration split (`cal_trigger_rate in [0.25, 0.65]`, maximizing Youden's `J = TPR_reasoning - FPR_code_ifeval`). Non-triggered items stay at `T = 1` directly from the computed `T = 1` cache; triggered items escalate to full `Uniform T = 3` with full probe + escalation NVML Joules metered.

**Slices (Deterministic Programmatic Verifiers Only):**
1. Reasoning (`46` held-out + `12` cal): `gpqa_diamond_nothink` (`20`, `max_new=16`), `math500_think` (`10`, levels 3–5, Think mode, `max_new=256`), `bbh_logic_nothink` (`16`, `max_new=16`).
2. Code and Instruction (`24` held-out + `8` cal): `humaneval_plus_nothink` (`12`, `max_new=128`, isolated subprocess sandbox), `ifeval_nothink` (`12`, `max_new=96`, programmatic two-constraint verifiers).

---

## 3. Pre-Registered Kill-Switches and Fuse F15 Settlement (Zero Goalpost Movement)

1. **`H_1339_Q1_ENERGY_BREAKEVEN`:** Under `1.80x` layer-evals/tok, Uniform `T = 3` requires `>= 44.44%` token reduction to break even in ideal compute. `CONFIRMED` if Uniform `T = 3` costs `>= 1.25x` NVML `J/net-solve` vs Stock `T = 1` on the combined Think+Code slice (`math500_think` + `humaneval_plus_nothink`); `FALSIFIED` if Uniform `T = 3` beats Stock `T = 1` in NVML `J/net-solve` across all five slices; otherwise `PARTIAL`.
2. **`H_1339_Q2_SELECTIVE_GATE`:** `CONFIRMED` if Selective `H(p1)` cuts total NVML Joules by `>= 25%` vs Uniform `T = 3`, retains `>= 70%` of Uniform `T = 3`'s reasoning gain over Stock `T = 1` (and drops `<= 2.5 pp` below Uniform `T = 3`), and eliminates `>= 70%` of Uniform `T = 3`'s code+IFEval regression vs Stock `T = 1` (or stays within `0.5 pp` of best when no regression occurs). `FALSIFIED` if NVML Joule savings vs Uniform `T = 3` are `< 20%` OR reasoning accuracy drops `> 2.5 pp` below Uniform `T = 3`.
3. **`H_1339_INTEGRITY`:** `PASS` requires `100%` identical pre/post chunked base weight SHA-256, `0` uint16 diffs and `0.0` FP64 KLD on Arm 0 parity, exact `Loop4-HC v3.0` sidecar SHA-256 verification, `min_arm_nvml_hz >= 15.0 Hz`, and `0` NVML transient errors.
4. **`F15_1339_SETTLEMENT`:** `COLLAPSE_FLAT` if `H_1339_Q2` triggers collapse (`< 20%` energy cut or `> 2.5 pp` reasoning drop) OR Uniform `T = 3` beats Stock on `J/net-solve` across all slices; `UP_RATCHET_CANDIDATE` if no collapse fires and `Q1 = CONFIRMED`, `Q2 = CONFIRMED`, and `H_1339_INTEGRITY = PASS`; otherwise `PARTIAL_HOLD`.

---

## 4. Hygiene and Cleanliness Guarantees

1. Zero modifications to shared base model directories or host caches; remote temporary staging and downloaded `34.82 MB` sidecar copy are wiped to `0 B` on exit.
2. Strict RFC 8259 JSON serialization (`allow_nan=False`), zero GPU UUIDs, zero hostnames, zero bytecode clutter, and `>= 95%` strict pragma-free zero-mock line coverage across all modules.
