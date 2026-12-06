# Conservation of Verification Work: Six Pre-Locked Falsifications, Sycophancy-Cost Coupling, and Out-of-Weights Exact Checks

**Abstract.** We pre-registered six empirical bets before seeing results, locked twelve SHA-256 pre-unseal specifications with zero post-lock edits, and opened all six independent audits simultaneously. All six primary bets failed (0/6, 10.1405 bits Shannon surprisal, mean Brier score 0.4717 vs 0.25 coin-flip). We burned roughly 6.5 GPU-hours across Tesla V100 and RTX 4090 hardware plus two one-shot blind external datasets (Pump.fun/MELT memecoins and Pantheon+SH0ES/NANOGrav astrophysics) to test whether heuristic wrappers save verification electricity.

Three mechanisms explain the losses: (1) removing reviewer sycophancy (73.1% -> 13.41% false agreement) cut confident hallucinations 3.0x (25.5% -> 8.5%) and lifted NetScore +8.50 (p = 0.00899) on a disjoint blind split, while raising real disagreement escalations to 74.69% and wall energy from 1.28x to 1.65x; (2) throwaway single-pass entropy probing erased 82.4% of selective-depth energy savings via re-prefill overhead (1.91% net Joule cut); and (3) width-normalized hidden-state anisotropy diverged below 0.50x across both independent clean small models (0.4929x, 0.4819x). Every number in this paper is programmatically verifiable from raw record-level logs bundled in this repository via `python3 -B verify_paper_claims.py`. Passing every check verifies internal consistency and measured boundaries only (`certifies_zero_unknowns = false`).

---

## 1. Upfront Scorecard: What We Bet, What We Lost, and What Survived

Prior to reading any result, we locked primary pass probabilities (`0.55–0.75`) and kill-switches across four GPU benchmarks and two one-shot 1-bit blind dataset rooms (`12` immutable pre-unseal SHA-256 seals recorded in `seals/PRE_UNSEAL_SEAL_CHAIN_DIGESTS.json`, `0` forensic rigging shadows triggered on unseal). Every loss below is recorded as a direct engineering failure of that bet and its compute cost.

| Study | Pre-Locked Hypothesis | Prior | Audited Outcome | Surprisal | Exact Failure Shape |
|---|---|---:|---|---:|---|
| **Study 1336** (`F13`) | Multi-token prediction + lazy table offload achieves `>= 1.50x` V100 speedup across primary quants | `0.65` | **HOLD / NOT UP** | `1.5146 b` | Primary-4 mean hit **`1.4382x`** (`1.31x–1.57x`), missing `1.50x` by `0.0618x`; net energy still dropped **`-16.0%` to `-20.3%` J/solve** with accuracy inside `[-1.0, +0.5] pp` (McNemar `p >= 0.625`). Unsloth dynamic quants held lower KLD vs neutral `Q8_0`. |
| **Study 1339** (`F15`) | First-token entropy gating (`H(p1)`) cuts looped-layer (`T=3`) NVML Joules by `>= 20%` | `0.55` | **COLLAPSE FLAT** | `1.1520 b` | Whole-arm NVML energy dropped **`1.91%`** (`1.93%` item sum) and reasoning retention fell to **`66.56%`** (`< 70%`). Throwaway `T=1` probe + `T=3` re-prefill on `49/70` escalated items (`+7,586.6 J`) erased **`82.4%`** of `21` skipped savings (`9,210.4 J`). |
| **Study 1341** (`F17`) | Width-normalized anisotropy replicates within `[0.67x, 1.50x]` of `Lyra-326M` on `SmolLM2-360M` and `Pythia-410M` | `0.70` | **COLLAPSE FLAT** | `1.7370 b` | Both twins independently breached the `< 0.50x` floor (`SmolLM2` head **`0.4929x`**, `Pythia` mid **`0.4819x`**). Weight-only QK skew (`46.03%`, `47.07%`, `47.42%`) and `H(p1)` beating stopping-energy (`3/3`) replicated. |
| **Study 1334b** (`F18`) | Blind cross-family verification + non-thinking tie-breaker beats correlated `3/4` at `<= 1.35x` baseline NVML Joules on fresh blind data (`N=320`) | `0.75` | **COLLAPSE FLAT** | `2.0000 b` | Accuracy gates passed (`+8.50` NetScore over correlated `3/4`, `p = 0.008991`; `13.41%` blind false-agree; `100%` tie-breaker visibility), **while honest `74.69%` (`239/320`) deadlock escalation drove NVML cost to `1.6494x` (`> 1.50x` collapse cap)**. |
| **Study 1345** (`F19`) | Blind 1-bit conjunctive room (`G1 AND G2 AND G3`) passes on unseen `Pump.fun`/`MELT` memecoin vault | `0.70` | **ROOM STAY (FALSE)** | `1.7370 b` | One-shot SQLite ticket burned forever. Post-burn Stage-2 autopsy showed `G1` (`2.35%` graduation of `18,223` creates) and `G3` (`-86.68%` 24h median return, `0.106%` liquid at `48h`) passed, while `G2` failed on a degenerate constant `creator` column (`n_unique = 1` across `46,139` rows). |
| **Study 1345** (`F20`) | Blind 1-bit conjunctive room (`A1 AND A2 AND A3`) passes on unseen `Pantheon+SH0ES` + `NANOGrav` vault | `0.75` | **ROOM STAY (FALSE)** | `2.0000 b` | One-shot SQLite ticket burned forever. Post-burn Stage-2 autopsy showed `NANOGrav` `A1` (`+78.35` excess kurtosis, `18.03% > 3 sigma`) and `A3` (`-82.95%` median RMS drop on whitening, `p = 0.000244`) passed, while `Pantheon+SH0ES` (`N = 1,580`, `13` surveys) refuted `A2` (`Kruskal-Wallis p = 0.239`, `Spearman(zHD, err) = -0.0279, p = 0.268`). |

**Totals across the 4 GPU bets:** `0/4` UP (`p_joint = 1.1812%`, `6.4035` bits, mean Brier `0.4444`). **Totals across all 6 bets:** `0/6` (`p_joint = 0.0886%`, `10.1405` bits, mean Brier `0.4717`).

### 1.1 Shannon Entropy Harvested, Miscalibration Tax, and Energy per Bit
Six binary verdicts carry at most `6.0000` bits of channel capacity by Shannon's source coding theorem. Realized surprisal (`10.1405` bits) exceeds `6.0000` bits strictly because of our prior miscalibration penalty:

| Information Metric | 4 GPU Fuses (`F13, F15, F17, F18`) | All 6 Fuses (`+ F19, F20`) | Meaning |
|---|---:|---:|---|
| Hard binary channel cap | `4.0000` bits | `6.0000` bits | Upper bound on binary switch output |
| Prior Shannon entropy `H(Y)` (independent) | **`3.6194` bits** | **`5.3120` bits** | Expected bits at locked priors (`0.55–0.75`) |
| Prior entropy (worst-case Group-A correlation) | **`2.6853` bits** | **`4.3779` bits** | Lower bound if `F13` and `F15` (`Qwen4-35B`) are `100%` coupled |
| Realized surprisal `-log2 P(y)` | `6.4035` bits | `10.1405` bits | Cross-entropy loss (`H(Y) + miscalibration tax`) |
| Overconfidence miscalibration tax (`S - H`) | `+2.7841` bits | **`+4.8285` bits** | Penalty for betting `0.55–0.75` and going `0/6` |

Updating a moderate Beta prior centered on our mean prior `0.683` (`Beta(6.83, 3.17)`, `n0 = 10`) on `0/6` (`0/5` conservative Group-A) yields **`2.1651` bits** (`1.7238` bits conservative) of Bayesian KL information gain on calibration, shifting posterior mean from `0.683` to `0.427` (`0.456`). Under a weak prior (`Beta(2.05, 0.95)`, `n0 = 3`), KL gain is **`2.6015` bits** (`2.2613` bits conservative), shifting posterior mean to `0.228` (`0.256`).

Across the four GPU studies, summed measured net NVML energy totaled **`1,508.1` kJ (`1.508` MJ / `0.419` kWh)**: Study 1336 held-out evaluation `297.3` kJ, Study 1339 four arms `303.7` kJ, Study 1341 three models `15.7` kJ, and Study 1334b unique voter runs `891.3` kJ. That equals **`416.7` kJ/bit** independent (`561.6` kJ/bit worst-case Group-A), roughly `1.49e+26x` the Landauer floor (`2.805e-21` J/bit). Unarmed Stage-2 continuous diagnostics add exploratory insight beyond `[4.38, 5.31]` pre-locked binary bits without counting toward pre-registered channel capacity.

### 1.2 Three-Tier Energy per Bit, No Free Lunch, and Minimal Viable Proxy Size
Comparing energy per pre-locked harvested bit across our six studies exposes a steep three-tier cost ladder, alongside three hard no-free-lunch limits that prevent naive cheap-proxy substitution:

| Discovery Tier | Studies | Net Energy / Prior Entropy `H2(p)` | Cost per Bit | Relative vs Tier 1 |
|---|---|---:|---:|---:|
| **Tier 0: Static archive CPU 1-bit rooms** | `F19`, `F20` | `< 0.2` kJ (`~2 s` CPU wall bound, not RAPL-metered) / `1.6926` b | `~0.1` kJ/bit | `~0.006x` |
| **Tier 1: Small-model GPU probe (`0.3–0.4B`, RTX 4090)** | `F17` | `15.7` kJ / `0.8813` b | **`17.9` kJ/bit** | `1.0x` |
| **Tier 2: Large-model GPU sweeps (`3B–35B`, V100)** | `F13` (`318.3`), `F15` (`305.9`), `F18` (`1,098.7`) | `1,492.3` kJ / `2.7381` b | **`545.0` kJ/bit** | **`30.5x`** |

Three strict no-free-lunch boundaries govern this ladder:
1. **Unbilled upstream data-generation cost:** Tier 0 looks roughly `3,500x` cheaper locally only because external astronomers (`12.5` years of NANOGrav radio timing plus HST/Pan-STARRS surveys) and Solana validators already paid megawatt-hours to generate those public archives. Reusing public data amortizes existing energy; it creates zero free energy.
2. **Non-interchangeable hardware substrate:** Static CPU archive checks cannot measure live GPU re-prefill taxes (Study 1339) or multi-model sycophancy deadlocks (Study 1334b). In addition, Tier 0 energy is a `~2 s` wall-time upper bound rather than a RAPL hardware integral.
3. **Minimal viable proxy size and distance boundaries:** Testing cheaply at Tier 0 or Tier 1 (`30.5x` lower cost per bit than Tier 2) remains valid only while the proxy stays on the same side of three phase walls:
   - *Competence floor:* A `300M` model scoring near `0%` on `GSM8K`/`HumanEval+` cannot measure `7B` blind disagreement deadlocks (Study 1334b); minimal viable proxy size is the smallest model with non-degenerate baseline competence on the target task.
   - *Roofline and memory-tier crossing:* A `326M` model runs HBM/cache-resident at `49.2` W, whereas a `35B` MoE spans `32` GiB HBM plus host-RAM/NVMe paging (Study 1336, Study 1339); offload and serving proxies must cross the same memory tier.
   - *Architecture, precision, and calibration seams:* Crossing `RMSNorm` to `LayerNorm+bias`, `FP16` to `BF16` (`Lyra-326M-Instruct` head anisotropy itself shifted `+19.7%` from `78.78` on V100 FP16 in Study 1333 to `94.28` on RTX 4090 BF16 in Study 1341 while weight-only QK curl stayed `46.03%` vs `46.029%`), or raw photometry to pre-calibrated `MU_SH0ES` (Study 1345 `F20`) breaks direct transfer.

### Integrity and Physical-Telemetry Verification
All four GPU runs passed independent read-only audits (`0/6` forensic rigging shadows triggered):
- **GPU-invariant matrix checksum (Study 1341 vs Study 1333):** `Lyra-326M-Instruct` weight-only QK skew measured **`46.029%`** on RTX 4090 vs **`46.03%`** on V100 (`0.00 pp` cross-GPU drift).
- **Bit-exact baseline replication (Study 1334b vs Study 1334):** On the diagnostic replication split (`N=320`), baseline single-model scores matched Study 1334 verbatim (`98` correct, `146` wrong, `76` abstain, NetScore `-15.0000`). On the brand-new `FRESH_BLIND_320` split (`0` exact, `0` 6-gram, and `0` task-ID overlaps with calibration or prior evaluation splits), baseline accuracy was `-1.57 pp` harder (`93` correct, `133` wrong, `94` abstain, NetScore `-12.5000`), confirming zero split tilting.
- **NVML thermodynamic conservation:** Integral energy conservation `|gross_J - mean_W * wall_s| / gross_J` held within `1.4e-7` to `6.2e-6` across all metered arms (`17.14–28.54 Hz` real polling jitter, `0` transient errors).

---

## 2. Four Mechanisms Behind the Losses (and Independent Literature Confirmation)

### 2.1 Sycophancy-Cost Conservation (Study 1334 vs Study 1334b)
A sycophantic reviewer looks cheap for the same reason a rubber stamp looks fast: it skips checking the work.

In Study 1334, showing Model 1's draft answer to Model 2 (`DeepHermes-Llama3-3B`) caused `73.1%` false agreement on Model 1's wrong answers. Because both models agreed early at Stage 1, adaptive NVML energy looked low (`1.280x` baseline). In Study 1334b, we made two surgical edits: (1) Model 2 answered strictly blind without seeing Model 1's draft, and (2) Model 3 (`Inkling-2-Mini`) ran non-thinking (`100.0%` visible coverage on `200/200` hard/hallucination items).

On `FRESH_BLIND_320` (`N=320`), blind Model 2 cut false agreement to **`13.41%` (`11/82`)**, beating correlated same-model `3/4` voting by **`+8.50` NetScore (`p = 0.008991`)**, cutting confident hallucinations **`3.0x` (`25.5% -> 8.5%`)**, and ranking `#1` overall (`+10.94` vs `-12.50` single model). Simultaneously, removing false Stage-1 agreement raised Stage-2 escalation to **`74.69%` (`239/320`)** and drove wall-clock NVML energy to **`1.6494x`** baseline (`146.45 kJ` vs `88.79 kJ`), breaching our `1.50x` collapse cap.

![Study 1334b Blind Cross-Family Verification vs Sycophancy-Cost Conservation](figures/fig_adaptive_blind_diad_1334b.png)

**Independent literature link:** Estornell & Liu (NeurIPS 2024) showed that multi-LLM debate collapses prematurely through sycophancy and conformity; Chen et al. (NeurIPS 2024) derived non-monotonic accuracy-vs-call scaling and cost blowups across mixed query difficulty. Study 1334b measures the physical coupling between both results: in adaptive cascades, sycophancy acts as a hidden compute discount that turns back into real electricity the moment you blind the reviewer.

### 2.2 Throwaway Re-Prefill Tax Erasure (Study 1339)
Throwing away a full prefill pass just to decide whether to run deep layers is paying twice at the toll booth.

Let `r_esc` be the escalation fraction, `S_skip` the energy saved per skipped item, and `C_throwaway` the discarded probe-pass plus re-prefill cost per escalated item. Positive net wall-clock savings require:

```text
Net Saved Joules = (1 - r_esc) * S_skip - r_esc * C_throwaway > 0
                 <=>  r_esc < S_skip / (S_skip + C_throwaway)
```

In Study 1339 (`Qwen4-35B-A3B-FP8` with `Loop4-HC` `T=3` middle-layer recurrence, `N=70` held-out items), our frozen first-token entropy gate (`tau_H = 0.1531 nats`) escalated `49/70` items (`r_esc = 70.0%`). The `21` skipped items saved `9,210.4 J`, while the `49` escalated items added **`+7,586.6 J`** of throwaway `T=1` probe plus `T=3` re-prefill work, erasing **`82.4%`** of gross savings and leaving **`1.91%`** net whole-arm energy reduction (`82,567.2 J` vs `84,171.5 J`). Meanwhile, prompt-split `T=3` (Arm 2) collapsed to `0/10` on `MATH-500` (`p = 0.03125`, `10/10` length-truncated).

![Study 1339 Loop4-HC NVML Joules and Selective Entropy Gating](figures/fig_loop4hc_nvml_selective_gate_1339.png)

**Independent literature link:** Elhoushi et al. (ACL 2024, *LayerSkip*) avoided this tax explicitly by executing contiguous early layers and reusing their KV cache zero-copy during deep verification. Cascade-routing papers likewise flag wasted cheap-pass compute whenever escalation rates exceed `50%`.

### 2.3 Cross-Architecture Anisotropy Divergence vs. Relative Invariants (Study 1341)
Absolute representation geometry did not transfer across clean small models on RTX 4090 (`32`-prompt Study 1333 corpus, `23.6–24.3 Hz` NVML). Both `SmolLM2-360M` (RMSNorm + SwiGLU + GQA, head ratio **`0.4929x`**) and `pythia-410m-deduped` (LayerNorm + learned bias + parallel residual, mid ratio **`0.4819x`**) fell below `0.50x` of `Lyra-326M-Instruct` width-normalized anisotropy. Two dimensionless properties still replicated across all three models:
- Bilinear `W_Q^T W_K` skew energy sat near the exact finite-`n` Gaussian baseline `(n-1)/(2n)` (`46.03%`, `47.07%`, `47.42%`), with 3-channel curl detection catching `100%` vs `25%` scalar (`0.00%` clean-hum false positives).
- Zero-decode first-token entropy `H(p1)` beat decode stopping-energy AUROC on `3/3` models (`+0.1823`, `+0.1875`, `+0.2552`).

![Study 1341 Lyra Twin-Candle Zero-Point Replication](figures/fig_lyra_twin_candle_1341.png)

*(Diagnostic caveat: `2/32` Pythia radial flips occurred strictly on exact `margin = 0.0` `bfloat16` ties from mixed BF16/FP32 norm paths and `topk`-vs-`argmax` tie-breaking; non-tie flips were `0/94` across all three models.)*

**Independent literature link:** Ethayarajh (2019) and Godey et al. (2024) established that self-attention induces anisotropy across architectures while its scale varies strongly by norm, width, and training corpus. Farquhar et al. (2024, *Nature*) established that semantic/pre-generation entropy detects confabulations reliably across models.

### 2.4 Blind 1-Bit Containment Rooms and External Ground Truth (Study 1345)
We ran two external public datasets through zero-peek 1-bit containment rooms (unconditional sub-gate execution, `3/3` synthetic truth/lie/schema canaries before touching real bytes, and atomic SQLite `BEGIN IMMEDIATE` one-shot burn tickets bundled in `evidence/study_1345_one_bit_oracle_rooms/burn_ledger_f19_f20.sqlite`). Stage 1 emitted strictly `1.0` bit per room (`F19 = ROOM_STAY`, `F20 = ROOM_STAY`). Opening the locked Stage-2 autopsy strictly after locking Stage-1 surprisal exposed two distinct failure modes:
- **Schema-cardinality blind trap (`F19`, `Pump.fun`/`MELT`):** Graduation rate (`2.35%`, `429 / 18,223` creates) and post-graduation collapse (`-86.68%` median 24h price change across `4,637` tokens; `0.106%` = `6 / 5,669` still liquid at `48h`) matched published Solana memecoin studies (`< 2%` graduation and rapid front-loaded mortality; Mancino et al., `arXiv:2512.11850`; `arXiv:2608.20271`). Gate `G2` failed solely because `melt_memecoin_list.jsonl` held a single constant string in its `creator` column (`n_unique = 1` across `46,139` rows, leaving `0` single-launch rows).
- **Genuine scientific refutation (`F20`, `Pantheon+SH0ES` + `NANOGrav`):** `NANOGrav` 12.5-year wideband pulsar residuals (`47` pulsars, `12,598` points) hit `+78.35` excess kurtosis (`18.03% > 3 sigma`) and dropped `-82.95%` median RMS under red-noise whitening (`p = 0.000244`, `13/13` paired pulsars; consistent with Alam et al. 2021). Conversely, `Pantheon+SH0ES` (`1,580` supernovae across `13` surveys) refuted both pre-registered `A2` assumptions: cross-survey Kruskal-Wallis residual heterogeneity was non-significant (`H = 15.04, p = 0.239`) and redshift error scaling was flat (`Spearman rho = -0.0279, p = 0.268`). Brout et al. (2022) already removed inter-survey zero-point offsets via `SuperCal-fragilistic` cross-calibration, while local peculiar velocities inflate low-redshift dispersion.

---

## 3. What Works Without Shifting the Bill: Exact Out-of-Weights Locks and Zero-Copy Reuse

Across all audited benchmarks in this series, verification energy dropped without hiding error in exactly two regimes:

1. **Out-of-weights closed verification (Study 1301, Study 1314, Study 1338b):** Prompt-only safety constitutions suffered `43.8%` escape rates (`C1`), `2.98x` NVML energy bloat and `43.8%` benign false refusals (`C2`), and `99%` cumulative multi-step collapse by `N = 35` turns on 35B models. Moving closed keys, permissions, and repository symbols into exact external SQLite/Merkle lookups achieved `0/48` escapes (`95%` upper bound `7.4%`) at **`0.0023 J/check`** (`-1.3%` net 35B energy) and `30,149/30,149` Merkle integrity, while synthetic lie-probe canaries cut silent verifier failures from `100%` to `9.2%` (`18 sigma`).
2. **Zero-copy state reuse (Study 1336):** Sharing the live decode KV/draft stream via multi-token prediction and lazy table offload delivered **`1.4382x`** mean speedup (`1.31x–1.57x`) and **`-16.0%` to `-20.3%`** net Joules per correct solve across `6/6` quantizations (`N = 200` `GSM8K` + `ARC-Challenge`) with accuracy delta inside `[-1.0, +0.5] pp`.

![Prompt Constitutions vs Out-of-Weights Exact Locks and Honest Non-Zero Residuals](figures/fig_prompt_is_not_a_constitution.png)

![Study 1336 Multi-Token Prediction and Lazy Table Offload on Tesla V100](figures/fig_localmaxxing_1336.png)

A lock on a closed list stops invented keys; it never checks unrecorded open-world facts. In our live browser/terminal side-by-side demonstrations (Study 1342 v2), exact local lookup caught peanut allergies and nonexistent API imports in `0.096–0.324 ms`, while an unlabeled bakery muffin and a runtime negative-total billing bug (`AssertionError: -500`) still required human checks and live test execution.

---

## 4. Engineering Takeaways and Limitations

1. **Conservation of Verification Work:** Adding a cheap heuristic gate in front of a noisy model moves cost across three buckets: hidden error (Study 1334 sycophantic `1.28x`), throwaway probe overhead (Study 1339 `82.4%` re-prefill erasure), or honest verification energy (Study 1334b blind `1.65x`). Cut the total bill via zero-copy state reuse (Study 1336, LayerSkip) or exact `O(1)` out-of-weights checks (Study 1314, Study 1338b).
2. **Audit cheap cascades for hidden sycophancy:** Any adaptive multi-agent verifier claiming both independence and `< 1.3x` baseline cost should report its Stage-1 early-exit false-agreement rate on Model-1 errors.
3. **Price blind verification honestly:** Blind cross-family checking cut confident hallucinations `3.0x` on unseen data, at `1.65x` wall Joules. Deploy it where `3x` fewer hallucinations justify `1.65x` electricity, or pair a much smaller blind verifier and re-measure precision.
4. **Upgrade 1-bit blind rooms with Patch 5 (Schema-Cardinality Canary) and `k-of-n` combiners:** Require data-free column cardinality (`n_unique >= 2` on grouping keys) before burning one-shot tickets, and use `k-of-n` hammock stacks rather than tall `AND` chains when aggregating independent noisy evidence trays.
5. **Hard scope walls (`certifies_zero_unknowns = false`):**
   - Our `0/6` batch (`mean Brier = 0.4717`) exposed severe prior overconfidence (`0.55–0.75`); future pre-registrations must anchor priors to empirical base rates without overcorrecting on `N = 6`.
   - Zero observed escapes (`0/48 -> 7.4%` upper bound) never proves `0%` real-world failure.
   - An independent zero-rot audit of our own `centaur-toolkit v0.2.0` found `11` live silent-pass bugs (including `NaN` ordering bypasses, horizon-blind KLD gates, and heavy-tail variance false alarms), confirming that verification harnesses themselves require adversarial mutation testing.

---

## 5. Independent Offline Verification

Every numerical claim, raw record count, NVML integral check, SQLite burn ticket, PNG metadata scan, and repository SHA-256 digest is verified offline with zero external Python packages:

```bash
python3 -B verify_paper_claims.py
python3 -B -m unittest discover -s tests -p "test_*.py"
```
