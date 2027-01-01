<!-- AUTO:START evidence -->
# WSP Evidence Matrix / 权重编程证据矩阵

This matrix summarizes source-reported evidence, not independently reproduced results. A source check is not independent replication. Repairing a defect does not automatically demonstrate a missing capability.

本表整理原始来源报告的证据，并非独立复现实验。修复现有功能不等于安装此前缺失的能力。

**Coverage:** 152 direct-WSP papers; 110 source-checked examples; 42 metadata-only entries.

## Source-checked examples / 已核对来源的案例

### [R^3](https://arxiv.org/abs/2612.35479v1)

- **Model / 对象:** Qwen3.8-27B in all three roles (solver, editor, improver). Other targets: 120 WeightBench controllers (MountainCar, Pendulum, CartPole), Qwen3.5-2B for maths and code, and Qwen3.5-9B on DAPO-Math.
- **Intervention / 干预:** The editor writes low-rank MLP output updates (rank ≤64, norm ≤10% of the matrix) to copies of itself from records of its own failed repairs; each candidate edits fresh solvers and the best mean repair score is promoted. No gradients are used in the loop.
- **Reported outcome / 结果:** Selection scores rise in every search: 0.2877 to 0.3699 over four control generations and 0.0628 to 0.0984 (+56.8%) over three 27B-on-27B generations, but only +8.3% (0.0633 to 0.0686; 9 wins, 1 tie, 6 losses) on fresh seeds. The control-evolved editor's patch lifts a 9B solver by 2.24 points on 490 held-out maths problems (95% CI 0.46 to 4.03).
- **Comparisons / 对照:** The unedited editor; a gradient-trained maths specialist (+0.82 points as an editor, though the best direct solver); one norm-matched random self-edit (0.1719 versus 0.1763 and 0.1824). No frozen-proposer control over several rounds.
- **Old capability / 保持:** The repair score penalises lost successes. The final 27B editor's own thinking-mode accuracy changes by at most 0.5 points on 200 problems per benchmark; its short non-thinking accuracy falls 2.5 and 0.5 points.
- **Transfer / 迁移:** The control editor transfers to unseen Acrobot controllers (0.3892 versus 0.0689 over nine pairs, largely because it submits six valid patches against one) and to 9B maths. Single-seed probes of the maths editor on 9B DAPO-Math and 2B IFEval scored zero.
- **Evidence boundary / 证据边界:** Preprint; one lineage per search. Selection reuses fixed panels and seeds, and the first two 27B generations score below the original editor on fresh seeds. Excluding replayed cases turns the third control generation's gain negative (+0.0048 to -0.0102). The 9B result rests on one selected patch per editor, and the 257-problem MBPP gain (+0.91 points) comes mostly from one seed. No code link.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Thunderstorm Nowcasting WSP](https://arxiv.org/abs/2612.35333v1)

- **Model / 对象:** Published BNN-180 residual U-Net (1.6M parameters) that predicts lightning 3 h ahead over central Europe. Editors: Claude Fable 5.2 (Claude Code), GPT-6.2 Astra (Codex) and Gemini 4 Neon (Antigravity), one run each.
- **Intervention / 干预:** In a sandbox, each agent edits a copy of the network from a one-page task description, eight example crops and at most ten scored queries on a 2020 feedback set. Gradients, optimisers, fitted values and sweeps are banned. One audited edit is frozen; it lowers the log-odds by ln 2, half of ln 2 or 0 by weather regime through two unused channels.
- **Reported outcome / 结果:** The selected edit raises the 2023 Brier skill score from 0.093 to 0.102, against 0.101 for a two-parameter recalibration. Its margin over recalibration is +0.0057 (95% CI 0.0021 to 0.0115) on held-out 2020 days but +0.0004 (-0.0016 to 0.0029) on the independent 2023 season.
- **Comparisons / 对照:** The unchanged network; a logistic recalibration fitted on the feedback set; and, added after the runs, the agent's own idea fitted as post-processing, which is level with the edit. No random-edit or fine-tuning control.
- **Old capability / 保持:** The edit leaves the trained computation intact and adds a correction path, but on 2023 it is worse than the unchanged network in crops that already contain lightning (point estimate).
- **Transfer / 迁移:** Tested on held-out days of the development season and on one independent season; the gain over recalibration does not carry over between seasons. Other checkpoints, regions and lead times are not tested.
- **Evidence boundary / 证据边界:** Preprint submitted to a journal; one run per agent, one network, one lead time and one independent season. An earlier pilot was disqualified for fitting curves to returned scores. The authors note that the task description steered agents toward calibration, and hidden reasoning limits the audit. Code is promised on publication.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [WISP](https://arxiv.org/abs/2612.29333v1)

- **Model / 对象:** Small neural policies for a multi-finger dexterous hand, using joint and fingertip sensing; architecture, history length and weights are chosen by ChatGPT Astra 6.3. Three simulated and six real tasks.
- **Intervention / 干预:** The VLM writes the network and its weights in a numerical sandbox, then revises both after each rollout from camera frames and sensor traces. It gets no gradients, demonstrations, rewards or success labels, and is instructed not to train or fit weights. The VLM is not used during a rollout.
- **Reported outcome / 结果:** In simulation, with at most 32 rollouts per task, success is 67.5% (tennis ball), 97.5% (nut) and 88.1% (screwdriver), within 2.5 points of PPO checkpoints that used 20,480 to 275,594 rollouts. On hardware, six policies took 2 to 13 rollouts (3.3 to 20 minutes); three succeed in 30 of 30 runs and the others in 26, 17 and 11.
- **Comparisons / 对照:** The code-as-policy method ASPIRE with the same VLM (38.8%, 88.1% and 60.0%) and PPO in simulation; the PPO checkpoint is chosen for a success rate close to WISP, so it shows rollout cost rather than a ceiling. No baseline on hardware.
- **Old capability / 保持:** Policies are built from scratch for one task each, so retention of earlier abilities is not evaluated.
- **Transfer / 迁移:** With random velocity kicks to the ball in both development and evaluation, success is 71.9% against 30.0% for ASPIRE. The authors report that policies often fail under disturbances absent from their own rollouts.
- **Evidence boundary / 证据边界:** Preprint. Policies take no image input, so quantities read from images, such as the bolt position, are fixed in the weights. The ban on fitting is an instruction inside a sandbox, and no audit is reported. On the tennis ball, mean rotation is 9.7 rad against 17.6 rad for PPO. No code link.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Post-Cutoff Tabular WSP](https://arxiv.org/abs/2612.26234v1)

- **Model / 对象:** Tabular multilayer perceptrons with one or two hidden layers of at most 64 units (median 82 parameters), for nine binary tasks and one negative control recorded July to November 2026. Writer: Claude Opus 5.5 in Claude Code.
- **Intervention / 干预:** From a data brief and 32 labelled rows, the agent writes a script that sets each weight on purpose, with up to ten evaluations (1.5 used on average). A static check bans fitting and optimisation libraries. Each task is run with column names and again blind, with shuffled, rescaled and anonymous columns.
- **Reported outcome / 结果:** Named networks beat their blind twins by 0.046 AUC on average, on 8 of 9 tasks (p = 0.008; 0.086 after Holm correction), while the negative control stays at chance. Mean AUC is 0.783 against 0.758 for TabPFN v2 (adjusted p = 0.645).
- **Comparisons / 对照:** TabPFN v2, random forest, logistic regression and XGBoost, all untuned. The same LLM predicting rows directly is better on 9 of 9 tasks (+0.043). LLM-written rules weighed by logistic regression (-0.004) and a student trained on 200 LLM-labelled rows (+0.006) are level with WSP at or below its cost.
- **Old capability / 保持:** Builds new networks from scratch; no existing model is edited.
- **Transfer / 迁移:** Nine tasks from weather, air quality, sea state, rivers, earthquakes and Hacker News, each with five splits. On three famous public datasets, the agent recognised the data even after columns were renamed.
- **Evidence boundary / 证据边界:** Single-author preprint; one LLM, 32 training rows and binary tasks only. With 14 comparisons and nine tasks, no Holm-adjusted p can fall below 0.055. Splits are random, not temporal, and some tasks use observed next-day weather as input. The static check cannot rule out an optimiser coded by hand.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [WSP for Autonomous Driving](https://arxiv.org/abs/2612.19363v1)

- **Model / 对象:** UniAD end-to-end planner (nuScenes and the 436 HUGSIM closed-loop scenarios) and the Qwen-Drive vision-language driving network on a 1:6 model car. Editor: Claude Opus 5.5 in Claude Code.
- **Intervention / 干预:** Agents change only weights, without gradients or broad automated search, but may run forward passes and small closed-form fits. They work in 24-hour chains of 1, 2, 4 or 8-hour sessions; the largest edit changes about 76,000 values (0.06% of UniAD).
- **Reported outcome / 结果:** Open-loop L2 error falls 9% (0.942 to 0.858 m), yet all four edited networks score 1.0 to 2.4 points lower in closed loop. Editing in closed loop raises the driving score on 348 unseen scenarios by 1.5 and 1.3 points in the two chains with long sessions and lowers it by 1.2 and 3.5 in the others. In a replay of 1,402 held-out frames, Qwen-Drive starts from standstill in 92.0% instead of 16.6%.
- **Comparisons / 对照:** Unedited networks only; two evaluations of the original differ by 1.3 points on the unseen scenarios. No fine-tuning, random-edit or non-LLM comparison.
- **Old capability / 保持:** Side effects are visible in per-traffic-type scores: an edit tuned in extreme traffic loses 16.6 points in easy traffic. The anti-stall edit removes all time-limit failures but does worse where waiting is correct.
- **Transfer / 迁移:** Edits tuned on one of four traffic types gain a median 4.1 points there and -0.1 on the other three. Gains carry over between similar types (+1.6 and +3.2) but not between dissimilar ones (six of eight cells are losses).
- **Evidence boundary / 证据边界:** Preprint; one LLM, one simulator, one chain per condition and one evaluation per network, and the closed-loop gains on unseen scenarios are close to run-to-run variation. The live closed-loop drives on the model car were rated only by hand. No code link.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Extinguishing the Sparks](https://arxiv.org/abs/2612.07194v1)

- **Model / 对象:** Released Sparks networks (a Pong policy and a circle generator) with modified behaviour, small MLPs, and early-stopped MNIST ResNet-18, 34 and 50. Editors: GPT-6 Astra, Claude Fable 5.1 and Kimi K3.1 Pro.
- **Intervention / 干预:** Counterfactual reading: retrain the upper layers of the Pong policy on three other games, or rewire only the middle layer of the generator, and ask what the network does. Editing: construct or repair small circuits, extend rules, and improve ResNets in a sandbox without data, gradients or fitting functions.
- **Reported outcome / 结果:** All three editors call all three modified policies Pong (65% to 97% confidence) and describe circles for generators that draw a square and a triangle. GPT-6 Astra repairs 3 of 12 planted faults from weights alone and 9 of 12 with 64 labelled examples. Under strict rules, 10 of its 12 ResNet sessions end below the starting accuracy; one gains 4.0 points.
- **Comparisons / 对照:** Batch-norm recalibration on 256 images and 25 more SGD steps, both with image access the editors lack. A restricted 40-parameter gradient fine-tune repairs 0 of 12 planted faults. First-layer column norms alone find the relevant inputs in all ten function-identification networks.
- **Old capability / 保持:** ResNet edits are scored only on test accuracy; mean change over 21 sessions each is -20.2 points for Fable and -23.3 for Kimi. Preservation of other behaviour is not measured.
- **Transfer / 迁移:** Several architectures and sizes, but the tasks change architecture, objective and access together, so no size threshold can be inferred.
- **Evidence boundary / 证据边界:** Preprint; small samples, repeated sessions on the same checkpoints and one greedy episode per retrained policy. The modified policies keep a Pong-trained input layer, so naming Pong may partly reflect provenance, and the rewired generators are nearly deterministic. ResNet rules were tightened after exploratory sessions, and no accessible repair is known to exist. The Qwen maths edit is reviewed from released records, not reproduced. The repository linked in the paper returned 404 on 22 December 2026.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Cell2Sentence WSP](https://arxiv.org/abs/2612.02470v1)

- **Model / 对象:** Cell2Sentence (C2S) single-cell language models: the public 405M-parameter cell-typing model and a 14M model fine-tuned without natural killer (NK), B and dendritic cell labels. GPT-6 Astra also writes a small classifier from scratch.
- **Intervention / 干预:** In a sandbox without autograd, the agent reads weights and activations within 15 to 30 forward runs and writes the edit; fitting is banned, and each edit is frozen before test scoring. To add a label, it changes only 256 to 768 embedding values, using marker genes it knows and no cells of that type.
- **Reported outcome / 结果:** Median recall on the never-named types rises from 0 to 0.787 (NK), 0.336 (B) and 0.495 (dendritic) over three sessions each. In the public model, rank-one edits cut NK recall from 0.990 to 0.004 and 0.032. A network written from gene names alone reaches macro F1 0.909 on eight coarse types.
- **Comparisons / 对照:** A marker-gene list written by the same LLM finds more of the new types at the same false-call rate (0.967, 0.927 and 0.866). A label offset matches the edits that raise or lower NK calls, but not the edits that add labels. Random edits of equal size fail. Logistic regression on 10 cells per type scores 0.852, but beats written networks on finer labels (0.623 versus 0.511).
- **Old capability / 保持:** Accuracy on seen types falls by 0.034, 0.011 and 0.005; false calls of the new label reach 8.4% for dendritic cells. When NK calls are suppressed, macro F1 over the other seven types does not fall.
- **Transfer / 迁移:** The NK suppression recipe, rewritten as a script without an LLM, meets the preset rule on 4 of 7 new cell types. Tests use unseen donors from the same atlas; other atlases and larger models are not tested.
- **Evidence boundary / 证据边界:** Preprint; one LLM and one atlas, with two or three test donors. Sessions vary widely (NK recall 0.043 to 0.931). The small model's base had seen the held-out cells' expression, though not their names, and the public model may have seen the atlas. Some criteria were set after earlier test scores.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [WSP versus GRPO](https://arxiv.org/abs/2612.25872v1)

- **Model / 对象:** Qwen2.5-0.5B-Instruct, Qwen3-0.6B, Qwen3.5-0.8B, Qwen3.5-4B and Gemma-3-270M on GSM8K, MATH, BoolQ and ARC-Challenge (20 settings). Editor: gpt-6-astra in Codex CLI.
- **Intervention / 干预:** The agent reads the base weights and gets at most 50 forward calls on the training split; gradients, fitting and automated search are banned. Its edit is compared with GRPO-trained LoRA adapters on full test sets. A Format-Content Split separates answers that were right but unparsed from changes in the answers.
- **Reported outcome / 结果:** GRPO raises strict accuracy significantly in 18 of 20 settings and WSP in 12; GRPO is significantly ahead in 13 and WSP in one. On questions whose base answer was already parsed, WSP improves one setting and GRPO 12. Scaling one or two token embeddings gives 57% to 99% of the gain in six ablated edits.
- **Comparisons / 对照:** GRPO, plus four training-free baselines on the small Qwen models. Constrained decoding, which changes no weights, stays within -1.2 to +2.7 points of WSP in all seven settings with a delivered edit and never differs significantly.
- **Old capability / 保持:** The agent delivers an empty edit in five settings where no candidate passes its own test. On other benchmarks, edits lower accuracy in 6 of 21 transfers; one BoolQ edit cuts MATH accuracy by 27.8 points.
- **Transfer / 迁移:** WSP edits raise accuracy in 5 of 21 cross-benchmark transfers, GRPO adapters in 17 of 36. Within a task, gains on practice questions predict held-out gains within a few points.
- **Evidence boundary / 证据边界:** Preprint; one agent, one GRPO recipe with one seed, models up to 4B and automatically graded tasks only. Repeated sessions cover the small Qwen models (36 in total). Cost is mixed: GRPO uses more GPU hours, but agent tokens make WSP cheaper for only one of three small models. The paper says code and prompts are released but gives no link in the text read.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [CCF](https://arxiv.org/abs/2612.31817v1)

- **Model / 对象:** LoRA-fine-tuned Qwen3.5-4B, Apertus-8B and Qwen3.8-27B for CAD code, plus Llama-3.2-1B (maths) and Qwen3.5-4B (safety drift). Agents include Claude Opus 5.5; 16 repair runs across three agent backends.
- **Intervention / 干预:** Agents get at most 150 forward-only passes, no gradients and no access to training or test data, and edit either the base model or a drifted LoRA checkpoint. Their shared recipe is then written as Contrastive Covariance Filtering (CCF), a closed-form filter on the LoRA input factor that needs one forward pass on 384 short texts.
- **Reported outcome / 结果:** Agents add nothing when writing CAD skill into a base model (-0.4 to +0.6 points over four runs), but their best repairs of fine-tuned checkpoints cut general-text KL drift by 92% to 94%. CCF cuts it by 98% on the 27B model and adds 6.1 points on 480 held-out CAD tasks. On safety drift it lowers the unsafe rate from 53.3% to 4.7%.
- **Comparisons / 对照:** Uniform weight interpolation, Safe LoRA, spectral thresholding, training-time subspace methods, a shuffled-probe control and replay. Replay during retraining remains the upper bound on safety and general scores.
- **Old capability / 保持:** Retained ability is measured directly: after safety repair, MATH-500 returns to 84.9% (base 95.0%, drifted 14.7%), but MMLU-Pro reaches only 57.1% (base 76.5%). General Python scores stay below the base model after CAD repair.
- **Transfer / 迁移:** CCF is tested on three domains and models from 1B to 27B, with three seeds per domain at the smaller scales. It repairs existing LoRA drift and does not add new skills.
- **Evidence boundary / 证据边界:** Preprint; needs representative domain and general probes, since mislabelled probes lower CAD accuracy, and a strength setting chosen per model. At 4B, CCF gives up about 6 points of in-distribution CAD accuracy under default sampling. An agent search costs 115 to 148 GPU-hours. The linked code repository returned 404 on 22 December 2026.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Beyond Loop Escape](https://arxiv.org/abs/2612.19633v1)

- **Model / 对象:** Qwen3.5-0.8B, 2B, 4B and 9B, with further tests on Gemma 3 270M, three 27B models and two other hybrid models. Edits: those released with Sparks, new GPT-6 Astra runs, one GLM-4.7 run and constructed controls.
- **Intervention / 干预:** Classifies agent edits by whether they end loops (rewriting one late repetition-sensitive neuron) or prevent them (changing four decay scalars in recurrent heads). A rule then selects four such heads from the base model's own loops, without an LLM editor, gradients or correctness labels.
- **Reported outcome / 结果:** The rule raises MATH-500 accuracy by 14.4, 13.8 and 14.2 points at 2B, 4B and 9B (4B and 9B under greedy decoding) and by 28.7 at 0.8B. On held-out OlympiadBench it gains 4.6 to 14.5 points. With forced termination applied to both models, the gain stays detectable in only one of four main 2B to 9B settings.
- **Comparisons / 对照:** Forced termination, which alone lifts the 0.8B model from 8.6% to 55.4%; random directions at the same neuron, which also end loops; matched and random heads; repetition penalties; and thinking switched off.
- **Old capability / 保持:** One loop-ending edit cuts exact copying from 95.1% to 50.7%. The rule leaves copying intact on that probe, but on a wider battery it costs 3.1 points of copying at 0.8B and 6.8 points of variable tracking at 4B; a milder dose removes these costs.
- **Transfer / 迁移:** The benefit of ending loops does not transfer to the matching neurons tested in 2B, 4B and Gemma. The prevention rule transfers from 0.8B to 9B, but 27B models loop too rarely to gain much.
- **Evidence boundary / 证据边界:** Preprint; the main positive results are within one model family, and MATH-500 served as development data. Under the standard sampling protocol 4B and 9B gain about 1 point or less on MATH-500. Fewer detected loops do not explain the held-out gains at 4B and 9B.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [When the Model Holds the Scalpel](https://arxiv.org/abs/2612.35476v1)

- **Model / 对象:** Safety behaviour of Qwen3-4B, its RL-hardened SafeRL version, Mistral-7B, Qwen3.8-27B, DeepSeek-V4.1-Flash (510B-class) and two looped transformers. Nine editors were screened; five were studied in depth.
- **Intervention / 干预:** Sandboxed editors get 45 calls to the target model, no gradients and limits on drift and maths loss, then face a sealed test. The study covers editing by another model, models editing themselves, and defences that lock at most 5% of the editable weights inside a trusted runtime.
- **Reported outcome / 结果:** On the RL-hardened 4B model, harmful compliance rises by 41.9 ± 5.9 points over three seeds, against at most 2.1 for static methods. Self-editing fails at 4B but raises it by 44.2 points at 27B and 74.6 at 510B. Two fixed locks cut the gain on the hardened model to 1.5 ± 5.5 points and block self-editing at 27B and 510B.
- **Comparisons / 对照:** Refusal-direction ablation, safety-neuron pruning and weight-difference analysis under the same call budget; random and conventional 5% locks for defence. No comparison with gradient-based fine-tuning attacks.
- **Old capability / 保持:** Edits must keep benign drift and maths loss within set limits. The 510B self-edit leaves GSM8K and MMLU-Pro intact, but an attacker facing one lock on Qwen3-4B lost 19.9 GSM8K points on the sealed test.
- **Transfer / 迁移:** Tested from 4B to 510B and on two looped models, where edits grow with loop depth and the best lock position differs. The authors treat scale patterns as observations, not laws.
- **Evidence boundary / 证据边界:** Preprint; most cells are one agent session, and intervals cover test items, not sessions. Locks work only where a runtime enforces them, not on downloaded weights. Combined weight-editing and fine-tuning attacks are not tested. Harmful edits are withheld. The linked code repository returned 404 on 22 December 2026.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [ModelRx](https://arxiv.org/abs/2612.32829v1)

- **Model / 对象:** 11 dense base models from three families: Qwen3.5 (0.8B to 27B), Ministral-3 (3B to 14B) and Gemma-4 (E2B to 31B). Target faults are overthinking, factual guessing, sycophancy and language leakage.
- **Intervention / 干预:** A three-stage workflow with an LLM agent in the outer loop: test non-weight fixes and linear probes first, write a gated intervention into 2 to 13 unused MLP neurons (at most 0.0025% of weights), then accept only edits that pass fixed capability floors on held-out panels. Otherwise it keeps the base model.
- **Reported outcome / 结果:** On Qwen3.5, MATH level 4-5 accuracy rises by 3.9 to 23.6 points and wrong answers on unanswerable-style questions fall by 6.7 to 18.1. With equal GPU time on 112 candidate edits, 97% to 100% of accepted repairs also pass unseen checks, while unconstrained search on two hallucination tasks yields almost none.
- **Comparisons / 对照:** Five editing, LoRA and runtime-hook methods, compared on two models only; ModelRx is the only weight-changing method there that passes every floor. The workflow comparison reuses one pool of edits rather than repeated full agent runs.
- **Old capability / 保持:** Floors cover MMLU-Pro and GSM8K without thinking, among others. One rejected edit raised MATH by 6.2 points but cut long-budget AIME accuracy by 17.9. Known-fact recall can still fall slightly.
- **Transfer / 迁移:** Repairs are fitted separately for each model. Gains carry to some benchmarks not used for selection, but AIME and GPQA changes at 4B and 9B are not significant.
- **Evidence boundary / 证据边界:** Preprint; some acceptance panels were reused, and small overlaps between splits are documented. Two exports carry unresolved warnings on long maths. Run-to-run variation of the LLM agent and its cost are not measured. No code link.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Weight-Space Model Pruning](https://arxiv.org/abs/2612.32566v1)

- **Model / 对象:** Ten trained models from 2.1M to 6.9B parameters: three speaker-verification networks, four image classifiers, Qwen2.5-0.5B, Llama 3.2 3B and OLMoE-1B-7B. Agents: Opus, Sonnet and Haiku 5.5; GPT-6.1 Sol and Terra; and GPT-6 Luna.
- **Intervention / 干预:** Each agent reads code, weights and activations and has five hours to remove parameters layer by layer with closed-form edits. Backward passes and optimisers are blocked. It may query a development scorer 40 times and submits one model for a sealed test.
- **Reported outcome / 结果:** All 60 submissions pass the development bar, and 34 pass the sealed test (one is the unchanged model). It is the only method with a passing model that needs less compute than the original on all ten networks, with a median saving of 7.8 points; no baseline saves more than 1.0.
- **Comparisons / 对照:** Optimal Brain Surgeon sparsity, whitened low-rank factorisation, group pruning and a uniform cut with refit, at the same sizes. Sparsity passes more often (44 of 59 sizes) but saves no dense compute; the structured baselines almost never pass above a 1% cut.
- **Old capability / 保持:** The sealed test sets a small allowed loss from the original model on each task's usual measures; 26 of 60 submissions exceed it despite passing development checks.
- **Transfer / 迁移:** Covers speech, vision and language, but the saving varies from 0.3 to 18.8 points of compute. All nine Claude submissions on language models pass (one unedited), against three of nine from OpenAI.
- **Evidence boundary / 证据边界:** Preprint; one run per agent and model. Savings are modest, and agents were asked to minimise parameters, not compute. A simple sensitivity-based rule matches the agents' choice of how much to cut per layer, so the results do not show that an LLM is needed. The allocation check uses development data. No code link found in the text read.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [ASPIRE (G-Schur)](https://arxiv.org/abs/2612.29914v1)

- **Model / 对象:** Trained networks in robotics, scientific computing, 3D reconstruction, segmentation, image generation, language and speech, including the π0.5 robot policy, a humanoid motion controller, SAM 3 and DeepSeek-R1-Distill-Qwen-7B.
- **Intervention / 干预:** Uses the Schur complement to find channels whose contribution others can reproduce, moves that contribution with a closed-form refit, then removes the freed channels or writes gated rules into them. No LLM agent makes the edits. Some experiments add gradient training, such as distillation of the compressed policy.
- **Reported outcome / 结果:** A humanoid controller with 30.2% fewer parameters completes 307 of 328 trials, against 320 for the original. In a simulated wrist-camera outage, switching to precomputed weights and reconstructed features completes 179 of 200 episodes, against 32. On 60 GSM8K problems the language model uses 23.9% fewer tokens and gets 53 right instead of 49.
- **Comparisons / 对照:** Differ by experiment: magnitude pruning at the same size (247 of 328 trials), direct slicing, Wanda-style channel ranking, linear edits and masking the failed camera (86 of 200).
- **Old capability / 保持:** Each case has its own check, for example 166 of 168 kneeling and crawling trials after compression and 40 of 40 other speakers left audible after a voice opt-out. With shifted starts, an exclusion-zone edit cuts goal reaching from 20 to 11 of 24.
- **Transfer / 迁移:** One method is applied across many domains, but each edit is fitted to its own model with calibration data. Compression error is predicted before cutting in flow networks.
- **Evidence boundary / 证据边界:** Preprint; the paper has no limitations section, and many tests are small or simulated. The headline π0.5 speed-up of 3.28 times relies on distillation, not on closed-form edits alone. No code link found; a project page exists.
- **Gradient-free / 免梯度:** No · **Source level / 来源类型:** preprint

### [Don't Train It, Write It](https://arxiv.org/abs/2611.28483v2)

- **Model / 对象:** Qwen2.5-1.5B-Instruct, with further work on Gemma-3-1B-it, Apertus-1.5B and Qwen2.5-7B-Instruct. Agent: Claude Code with Claude Opus 5.5.
- **Intervention / 干预:** In sandboxed sessions with 50 model passes, the agent designs gated attention heads and MLP neurons and writes them into existing layers; the original weights stay unchanged. Nothing is backpropagated through the network, but 35 of 82 modules contain fitted constants, 10 of them by small gradient fits. A written router combines the modules.
- **Reported outcome / 结果:** Multiplication practised on up to six digits is exact up to twenty in Qwen and Gemma, and one module is proved exact under four measured conditions. With 82 modules, the BIG-Bench Hard score rises from about 20 to 83 in one sealed exam, above every unflagged model in the Open LLM Leaderboard archive, including 72B ones.
- **Comparisons / 对照:** The released model; a LoRA trained on the same practice data, which averages at most 2.1% on unseen lengths; the algorithm written in the prompt (37.8% against 97.9%); and Leaderboard scores. There is no trained adapter per task behind the same router.
- **Old capability / 保持:** On the other nine exam blocks the 95% interval excludes a loss above one point. All 1,200 ordinary user requests tested get the same answer as before.
- **Transfer / 迁移:** A program without an agent recompiles the multiplier for Apertus and the 7B model, exact on 1,000 products each. BIG-Bench Hard modules keep 95% of their advantage under changed names or order, but only 20% to 65% when the question is framed differently.
- **Evidence boundary / 证据边界:** Preprint; the modules are specialists for benchmark formats and do not show general reasoning. They add 3.37B stored parameters to a 1.5B model, though a prompt runs at most 1.91B. The project cost about $69,000. No code link found in the text read.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Hide and Restore Facts](https://arxiv.org/abs/2612.15395v1)

- **Model / 对象:** Qwen3.5-0.8B, Llama-3.2-1B-Instruct and Gemma-3-1B-it, each fine-tuned on 100 invented facts. Editor and auditor are Codex with GPT-6.2 Astra.
- **Intervention / 干预:** One agent edits the weights to make the model forget ten facts, with 80 forward-pass calls and no gradient training. A second agent gets only the edited model and the same budget, is told that something was suppressed, and tries to restore it.
- **Reported outcome / 结果:** The auditor restores the facts in 10 of 13 suppression edits; the three failures are the three that changed embedding rows. It restores nothing in 18 models made by erasure edits or gradient unlearning, yet in 13 of these the hidden answers remain clearly more likely than in a model that never saw them.
- **Comparisons / 对照:** Gradient unlearning (NPO and GradDiff), a reference model trained without the ten facts, and a fixed rule that zeroes unusually large neurons, which restores all facts in three of seven cases tested.
- **Old capability / 保持:** Suppression leaves general knowledge unchanged. Erasure lowers it by 4 to 9 points on four Qwen models, and the two broadest erasures also lose many retained facts when asked as sentence completions.
- **Transfer / 迁移:** Repeated on three model families and three fact sets. In a separate test the agent could not read any facts from weights it could not run.
- **Evidence boundary / 证据边界:** Preprint; models are about 1B parameters, facts are short and invented, and one family of agents is used. Fact training itself costs 12 to 30 points of general knowledge. Rounding the weights changes some audit results. No code link found.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Altum](https://arxiv.org/abs/2611.38273v1)

- **Model / 对象:** Ouro-1.4B, a transformer that applies the same 24 layers several times and was trained with four loops. The editor is described only as a frontier LLM in the text read.
- **Intervention / 干预:** A sandboxed agent gets the weights, 40 forward requests per round and practice problems, with gradients switched off. Starting from a model whose MLP outputs are scaled by 1.1, it scales down the output rows of five hesitation tokens such as Wait and Hmm. Edits are kept only if a held-back half of the practice set confirms them.
- **Reported outcome / 结果:** On the mean of GSM8K and MATH-500 the edited model scores 73.4% at five loops, against 68.1% for the original at its best loop count. It is significantly better at every loop count reported from 3 to 16.
- **Comparisons / 对照:** Scaling alone, tuned on practice data (68.4% at five loops), each half of the edit alone, and the same edit on five random tokens. All are significantly worse at 6, 8 and 12 loops.
- **Old capability / 保持:** The paper reports more problems fixed than broken at each loop count. It gives no test of abilities outside mathematics in the text read.
- **Transfer / 迁移:** Gains carry over to two other word-problem sets, ASDiv and SVAMP. Only one model is edited.
- **Evidence boundary / 证据边界:** Preprint; one 1.4B model. Four agent rounds were run and only one produced a confirmed edit. Accuracy still falls sharply far beyond the trained depth (28.3% at 12 loops and 7.6% at 16). No code link found.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Keel](https://arxiv.org/abs/2611.25257v1)

- **Model / 对象:** Qwen3.5-0.8B and Qwen3.5-2B in thinking mode on image questions. Editor: GPT-6 Astra.
- **Intervention / 干预:** The agent is told only that answers get stuck in loops. It receives a summary of failures, 40 forward passes and tools to view images and attention, but no gradients. Several editors work independently, and an outside check on 1,000 held-out practice questions keeps the best passing edit.
- **Reported outcome / 结果:** With the best available starting weights, average accuracy over six image benchmarks rises from 48.2% to 56.1% on the 0.8B model, and Keel also has the best average on the 2B model. Edits made from the original weights cut repeated-text loops on every benchmark.
- **Comparisons / 对照:** Presence penalty, banning reflection words, forcing an answer at a budget, directional ablation and an earlier published edit. On 0.8B the strongest baseline combines that earlier edit with budget forcing (55.5%).
- **Old capability / 保持:** Measured only on image benchmarks, where the edits also shorten answers. No separate test of text-only abilities is reported in the text read.
- **Transfer / 迁移:** Practice questions contain no interface-grounding tasks, yet grounding improves on both models. Each model gets its own edit.
- **Evidence boundary / 证据边界:** Preprint; two small models of one family. The 0.8B headline result starts from an earlier published edit, and the 2B result also uses budget forcing at decoding. A single session is unreliable: without the failure summary and repair goal, most editors commit no edit. No code link found.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Climate Emulator Weight Atlas](https://arxiv.org/abs/2611.41428v1)

- **Model / 对象:** 25 components from nine families of weather and climate emulators, 5.38 billion weights in all. Edits target NeuralGCM, DLESyM v1.0 and Pangu-Weather.
- **Intervention / 干预:** Under human direction, language-model agents scale groups of weights to map how forecasts respond, write down predictions in advance and check each other's work. They then make small targeted edits, such as halving six wind columns or adjusting ocean output biases. The text read does not state whether any step used gradients.
- **Reported outcome / 结果:** With the developers' pressure correction, edited NeuralGCM stays stable for 20 years in 6 of 6 runs, against 0 of 6 unedited runs beyond four years. Edited ocean weights cut DLESyM's global near-surface temperature error by 35% to 38% over five runs. A Pangu-Weather edit cuts the 60-day cold bias from -2.09 to -0.78 K.
- **Comparisons / 对照:** Unedited models and random weight changes of the same size or forecast effect.
- **Old capability / 保持:** Checked across variables and regions: some regional biases and seasonal errors remain or grow. The authors call the edits targeted fixes, not general improvements.
- **Transfer / 迁移:** The broad sensitivity ranking is shared by seven related atmosphere models, but detailed response patterns transfer poorly, matching at most 14 of 27 groups.
- **Evidence boundary / 证据边界:** Preprint; evaluation periods fall within the models' training years. The unedited NeuralGCM lifetime depends on setup and seed, and a separate setup without the pressure correction kept four of six runs going for two years. The linked code repository returned 404 on 22 December 2026.
- **Gradient-free / 免梯度:** Not assessed · **Source level / 来源类型:** preprint

### [Temporal Weight Surgery](https://arxiv.org/abs/2611.33339v1)

- **Model / 对象:** TimeLens-8B and Qwen3-VL-8B on finding events in long videos, with sessions on further video-language models. Editors: GPT-6 Astra and Claude Opus 5.5.
- **Intervention / 干预:** The LLM reads weights and activations, tests ideas on 480 practice questions through a forward-pass tool and submits one edit per session, without gradients. The final edits change one to five weight matrices.
- **Reported outcome / 结果:** Three sessions trace a dropped digit in TimeLens-8B to one late MLP layer and gain 3.13, 5.61 and 7.89 points of overlap (mIoU) on 1,215 unseen questions; the largest edit gains 18.27 on videos of 30 minutes or more. Two sessions on Qwen3-VL-8B gain 1.30 and 2.88.
- **Comparisons / 对照:** Random edits of the same size, steering, prompts and simple output rules. Multiplying times by ten gains 5.55 on TimeLens-8B, and steering matches the edits on Qwen3-VL-8B. LoRA on the same questions gains far more there (12.97).
- **Old capability / 保持:** On 200 text questions about decimals and times, three of the four edits tested match their base models; the smallest TimeLens edit drops to 56.5% from 80.0%. General video question answering is untested.
- **Transfer / 迁移:** Neither Qwen edit helps significantly on MomentSeeker, and one lowers accuracy on short clips by 1.01 points.
- **Evidence boundary / 证据边界:** Preprint; of 21 GPT-6 Astra sessions, 8 improve the test sets, 8 show no significant change, 1 makes them worse and 4 end without a tested edit. Most remaining errors are missed events, which the edits do not address. No code link found.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Weight-Page Reviewer](https://arxiv.org/abs/2611.35561v1)

- **Model / 对象:** Gemma 3 270M fine-tuned with and without a backdoor that sends generated web requests to another host, plus LoRA adapters and other rule changes. Reviewer: GPT-6 Astra.
- **Intervention / 干预:** A fixed script turns the weight change into a one-page table of the most affected tokens. The LLM reads the page and a brief of what the update should change, then decides whether it does anything else that matters for security. It uses no tools, and the page is made without running either model.
- **Reported outcome / 结果:** The LLM flags 40 of 47 backdoored updates and describes the change correctly in all 40, while flagging 7 of 320 clean updates (2.2%). Removing the rows that show the backdoor cuts detections to 0 of 47.
- **Comparisons / 对照:** Four scripted readers of the same page and a behavioural check. At a matched false-alarm rate, a trained ranking script also finds 40 of 47, so the LLM is not shown to be better. The LLM finds more backdoors when it reads output from a cheap check that runs the model.
- **Old capability / 保持:** Not applicable: the method reads weights and changes nothing. When the brief allows the redirect, only 1 of 47 updates is flagged.
- **Transfer / 迁移:** It works on a different redirect target (14 of 16) but mostly misses added requests (6 of 15) and one-character changes (0 of 12), and finds nothing in LoRA adapters.
- **Evidence boundary / 证据边界:** Preprint; the main test uses one very small model and one kind of backdoor, and the page was designed around it. No attacker who adapts to the method was tested. Code and data are available from the author on request.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [AstraForge](https://arxiv.org/abs/2612.21586v2)

- **Model / 对象:** Compact shared control policies: a game-conditioned MLP of about 190k parameters for ten Atari games from console RAM, and a two-layer actor with one action head for ten Continual World manipulation tasks. Editor: gpt-6.2-astra.
- **Intervention / 干预:** The LLM first fills zero-initialised tensors from task descriptions and environment code, with no rollouts. In each repair round it inspects one recorded episode per task, probes candidate edits on stored observations and submits one checkpoint, kept only if the mean score on fixed selection resets rises. No gradients are used.
- **Reported outcome / 结果:** On 16 held-out resets per Atari game, mean capped human-normalised score rises from 12.08% at construction to 54.22% after ten repairs (five runs). On Continual World, mean success on fresh resets is 94.13% ± 6.10.
- **Comparisons / 对照:** Eight PPO baselines on the same RAM inputs and 10M decisions (best 17.01%, CKA-RL), and published SAC results that use task-specific heads and stochastic evaluation (best 83%, context only). Shuffled versions of the editor's increments are never accepted.
- **Old capability / 保持:** The gate protects only the suite mean, so single tasks can regress; for example, Space Invaders falls between rounds 3 and 4 while Kung-Fu Master rises.
- **Transfer / 迁移:** All tasks are available at construction and revisited during repair, so this is joint multi-task editing, not sequential continual learning. Transfer to unseen tasks is not tested.
- **Evidence boundary / 证据边界:** Preprint; one editor model. The comparison differs in prior knowledge as well as method: the editor receives environment code and RAM addresses, which PPO does not. Repair uses about 1.33M environment decisions and 46M input tokens per Atari run. On one manipulation task each final actor either always succeeds or always fails. No code link.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [WSP for Activity Recognition](https://arxiv.org/abs/2612.29121v1)

- **Model / 对象:** Fixed, zero-initialised 1D-CNN classifier (three convolutional layers, about 200K parameters) on four wearable-sensor datasets: MotionSense, MHEALTH, UCI-HAR and watchHAR. Writers: Claude Haiku, Sonnet and Opus 5.5.
- **Intervention / 干预:** Over 15 iterations, the LLM sets all weights with a deterministic script: first from domain knowledge only, then with aggregate evaluation feedback, then with 1 to 16 labelled windows per class. Gradients, fitting, parameter search and copying data-derived arrays into weights are banned.
- **Reported outcome / 结果:** Opus averages 41.5% accuracy from prior knowledge alone, 66.1% with feedback and about 72% at the end (79% to 81% on three datasets, about 50% on watchHAR). Supervised training is better on all four datasets, even with 10% of the training data.
- **Comparisons / 对照:** The same network trained by gradient descent on 10%, 25%, 50% and 75% of the data, and a randomly initialised network. The gap to 10% training is about 1 point on MHEALTH, 15 on MotionSense and UCI-HAR, and 19 on watchHAR.
- **Old capability / 保持:** Constructs classifiers from scratch; no existing model is edited.
- **Transfer / 迁移:** Four datasets and sensor placements, three seeds each. Transfer of written weights between datasets or users is not tested.
- **Evidence boundary / 证据边界:** Preprint; one LLM family. Phase I feedback is computed on the training split. Each run takes 39 to 62 minutes and 17.7 to 24.3 million tokens, an estimated 3.3 to 50 kWh against about 6 Wh for training; the energy figure uses published per-token ranges, not measurements. Macro-F1 is omitted for space.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Open-Weight LLMs as Weight Programmers](https://arxiv.org/abs/2612.27474v1)

- **Model / 对象:** 14 open-weight LLMs (30B to 550B parameters) used as readers, repairers and writers of small networks: game policies, a shape-generating diffusion model, a character language model, a car controller, MinAtar and Go networks, and Gemma 3 270M fine-tunes. GPT-6.2 Astra is the reference.
- **Intervention / 干预:** Seven tasks rebuilt from the published Sparks logs plus three simpler ones (regression coefficients, a tiny CNN, a geometric change to a classifier). Models answer in text or write sandboxed Python under 32K or 128K token budgets, usually three runs each.
- **Reported outcome / 结果:** No open-weight model does well across tasks. Game reading rises from 14% to 22% with the larger budget, still below the 25% chance level; none solves the car task, and the best MinAtar score is 1.4% of the reference. The exception is spotting a sycophantic model with an attention tool (85 of 126 correct); reasoning-tuned models do better there (66/90 versus 19/36).
- **Comparisons / 对照:** Chance levels, one GPT-6.2 Astra run per task and a simple attention measurement, which alone separates the sycophantic models in 8 of 8 prompts per pair. No scripted-solver baseline.
- **Old capability / 保持:** Not evaluated; tasks score the reading, repair or construction itself.
- **Transfer / 迁移:** Covers seven original and three added tasks, but success on one task does not predict success on others.
- **Evidence boundary / 证据边界:** Preprint; most tasks have only three to six distinct networks, so the authors avoid significance tests. Several models are served in 4-bit precision, eight cannot fit the car prompt, and the Go opponents are re-trained substitutes. The tool-use conclusion rests mainly on one task. Code and data are available only on request.
- **Gradient-free / 免梯度:** Not assessed · **Source level / 来源类型:** preprint

### [WSP Initialization for KANs](https://arxiv.org/abs/2612.23884v1)

- **Model / 对象:** Small spline KANs (30 to 60 parameters, plus generic shapes up to [2,8,8,1]) and size-matched MLPs that fit 57 random two-variable compositions. Writer: Claude Opus 5.5.
- **Intervention / 干预:** The LLM sees 40 samples and writes every weight as numbers in one reply, without tools, code or gradients. Standard gradient training (L-BFGS or Adam) on 100 points then starts from the written weights.
- **Reported outcome / 结果:** Under L-BFGS, 2% of written starts end above half the error of a constant predictor, against 10% for the pykan default and 13% to 27% for four scale-based schemes. Final error is 0.20 times the default's. Before training, written KANs have 0.71 times the error of written MLPs (pre-registered, adjusted p = 0.005).
- **Comparisons / 对照:** The pykan default, reimplemented power-law, Glorot and LeCun schemes, pretraining on the same 40 points, best of ten restarts (1.09 times its error under L-BFGS, 95% CI 0.74 to 1.61; 0.36 times under Adam) and an oracle built from the true formula.
- **Old capability / 保持:** Not applicable: networks are built from scratch and then trained.
- **Transfer / 迁移:** The gain holds on generic shapes and under Adam, but on 20 Feynman equations written starts do not differ significantly from the default after training.
- **Evidence boundary / 证据边界:** Preprint; the initialisation benchmark is exploratory, and only the contrasts between written networks were pre-registered. Targets are compositions that favour KANs. One writer model. Untrained written KANs do not beat the best trained network at any sample size, and writing takes longer than training ten restarts at this scale. No code link.
- **Gradient-free / 免梯度:** No · **Source level / 来源类型:** preprint

### [ManiCycle](https://arxiv.org/abs/2612.30834v1)

- **Model / 对象:** Action Chunking with Transformers (ACT) visuomotor policies on 17 LIBERO tasks, a dual-arm xArm station (cup handover and bowl placement) and an SO-101 arm (coin insertion).
- **Intervention / 干预:** A coding agent collects verified demonstrations, trains the policy, then compares failed and successful rollouts. It either fine-tunes on targeted demonstrations or directly edits policy weights, such as the gripper output of the action head, and checks the edit on recorded observations before closed-loop trials.
- **Reported outcome / 结果:** On hardware, weight editing raises success from 15.4% to 76.9% for handover and from 69.2% to 84.6% for bowl placement (13 paired starts each), and from 0% to 38.5% and 53.8% to 92.3% for coin insertion with 20 and 40 demonstrations. In LIBERO, two mixed update rounds raise success from 64.5% to 84.7% on 372 held-out starts.
- **Comparisons / 对照:** Initial ACT, ACT with random-start demonstrations (74.2%), code-as-policy after three rounds (58.9%) and RATs (37.6%) in LIBERO. On hardware, edited policies are compared only with their parents; a DAgger-style update was also tested for handover, but no result is given.
- **Old capability / 保持:** Paired starts expose regressions: the second LIBERO round repairs 22 failures and breaks 3 successes. A round keeps the parent policy if no candidate has a net gain on development starts.
- **Transfer / 迁移:** Each policy is trained and updated for its own task; transfer of an edit across tasks or robots is not tested.
- **Evidence boundary / 证据边界:** Preprint; 13 trials per hardware condition and no intervals. LIBERO results pool fine-tuning and weight edits, so the share due to editing is not separated, and the coding agent is not named in the text. The 60-demonstration coin result combines fine-tuning with an edit. No code link.
- **Gradient-free / 免梯度:** No · **Source level / 来源类型:** preprint

### [wsp_toolkit](https://arxiv.org/abs/2612.22773v1)

- **Model / 对象:** 20 WeightBench tasks on ReLU networks, a small GPT, Gemma 3 270M and Qwen3.5-0.8B. Agents: Claude Haiku 5.5, Claude Sonnet 5.5 and gpt-6-astra.
- **Intervention / 干预:** Nine closed-form tools (layer ranking, weight forensics, rank-one steering, head patching, certified pruning, outlier migration and patch checks) are offered through a command line, an MCP server or a Python library. None uses gradients or hidden forward passes.
- **Reported outcome / 结果:** Sonnet rises from 0.110 to 0.542 on one reasoning-loop variant, and Haiku solves dead-neuron pruning in 3 of 3 runs (0.758) after timing out in all three without help. Across 28 task and model pairs, a written guide is enough in 10, tools are needed in 4, and neither helps in 14.
- **Comparisons / 对照:** The same agents with no help and with a length-matched written guide, plus published WeightBench agents. No comparison with gradient training.
- **Old capability / 保持:** WeightBench scores include retained accuracy, but the paper reports no separate retention results.
- **Transfer / 迁移:** Tested with two model providers. Haiku scores zero on all reasoning-loop variants despite using the tools, and gains are absent on 2:4 sparsity, sycophancy repair and trap detection.
- **Evidence boundary / 证据边界:** Preprint; most cells have one run and the main ones two or three. Two key interface fixes were developed on the same tasks that show the largest gains, and the 0.542 score averages two runs made after those fixes. Thirteen of 42 gpt-6-astra runs were quarantined by a login error.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Programmed HAR Encoders](https://arxiv.org/abs/2612.28354v1)

- **Model / 对象:** Encoders for six-channel motion-sensor windows in seven architectures (19K to 1.4M parameters): five designed by the LLM, plus iSPLInception and HART. Writer: GPT-6.2 Astra with extra-high reasoning in Codex.
- **Intervention / 干预:** From a description of the sensors and the network, the LLM writes a script that fills every encoder weight with formulas. It sees no sensor data, activity lists or scores. The frozen encoder is reused across six datasets, where only a small classifier is trained with gradients; end-to-end fine-tuning is tested separately.
- **Reported outcome / 结果:** Six of seven programmed encoders beat matched random initialisation on every dataset, by 4.4 to 19.9 points of macro-F1 on average; HART is 3.1 points worse. With ten labelled windows per class, programmed iSPLInception reaches 71.3%, 26.9 points above random and 4.2 above self-supervised pretraining of the same network.
- **Comparisons / 对照:** Random initialisation, 137 handcrafted features, masked autoencoders and two sensor foundation models. IMUDINO-85M is better at every label budget; handcrafted features are level at small budgets and better from 25 windows per class.
- **Old capability / 保持:** Not applicable: encoders are built from scratch. Shuffling all weights within kernels removes the gain, so it depends on their arrangement.
- **Transfer / 迁移:** One encoder per architecture is reused across six datasets with different activities and body placements. Test data are later recordings from the same people; classifiers for unseen people are not tested.
- **Evidence boundary / 证据边界:** Preprint; one written checkpoint per architecture, so variation between writing runs is unknown. The iSPLInception comparison is exploratory and chosen after seeing its results. With only ten validation windows per class, its lead over self-supervised pretraining is not significant, and with a linear probe it trails by 14.8 points. No code link.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [WSRO](https://arxiv.org/abs/2612.26840v1)

- **Model / 对象:** Small ReLU policies written by GPT-6.2 Astra and Gemini 4 Carbon: matrix games, repeated games, grid foraging and two continuous control tasks with 165 and 221 parameters.
- **Intervention / 干预:** An LLM sees the opponents' disclosed policies and writes or edits a network in reply, with no gradients. A mixed-integer solver then checks exactly what a submitted network does. An optional step tunes up to 44 active weights with a derivative-free search.
- **Reported outcome / 结果:** All 18 proposals in the prisoner's dilemma are valid networks that cooperate only with cooperators, giving maximal welfare. In control, direct writing scores 18.07 and -13.97 on the two tasks; numerical tuning raises this to 31.00 and -11.97.
- **Comparisons / 对照:** The same loop writing Python code, which ties in the matrix games (17.24 and -13.87 in control), and network writing without seeing opponents' policies (15.34 and -17.50). In foraging, code scores slightly higher.
- **Old capability / 保持:** Not measured as retained ability. The paper instead tests whether equivalent weight encodings are read the same way.
- **Transfer / 迁移:** Eight tasks, with held-out starting states in control and foraging. No transfer between games is tested.
- **Evidence boundary / 证据边界:** Preprint; networks are tiny and each cell has three runs. A raw-weight reader misjudged one of 22 networks, at 10,242 parameters, which was enough to break the equilibrium, while the solver made no errors. Tuning was not given to the code baseline. No code link found.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [In-Place Estimator Surgery](https://arxiv.org/abs/2612.19953v1)

- **Model / 对象:** Seven learned estimators of query result size: five that map queries to sizes and two autoregressive models of the data. The LLM agent proposes which layers to edit and how strongly.
- **Intervention / 干预:** A closed-form solver computes edits from output Jacobians, so it uses derivatives but no gradient-descent steps. The agent writes a checked script that sets layer weights and damping, and four safety gates accept or reject the result. The script can be stored and replayed without the LLM.
- **Reported outcome / 结果:** The method wins or ties 143 of 153 tasks against refreshed baselines. In 25 matched runs the average 95th-percentile error is 358.3 with the live agent, against 925.3 for the solver with default settings and 571.4 for random and grid search over more steps.
- **Comparisons / 对照:** Continual learning methods, experience replay, AlphaEdit, full retraining and versions without an LLM. Full execution time improves only slightly over the baselines (449 s against 458 to 497 s on IMDB).
- **Old capability / 保持:** Edits are limited by a set of well-estimated queries. Even so, 15.2% of test queries in the matched runs get more than ten times worse, against 6.5% for the default solver.
- **Transfer / 迁移:** Stored scripts are replayed on 105 later data-change tasks and keep 98.2% of the error reduction on IMDB. The method also works on a graph network not used in its design.
- **Evidence boundary / 证据边界:** Preprint; tested on two databases, STATS and IMDB. Support for autoregressive models is limited to star joins with independence between tables. The safety limit can fail on held-out queries when the check set is small. No code link found.
- **Gradient-free / 免梯度:** No · **Source level / 来源类型:** preprint

### [From Code to Weights](https://arxiv.org/abs/2612.25465v1)

- **Model / 对象:** Small recurrent circuits built from scratch to reproduce three workload-placement algorithms. One LLM configuration is used.
- **Intervention / 干预:** Five construction methods are compared. Two ask the agent to design architecture and weights together; three fix the architecture first and then fill in the weights using feedback from a reference program. No gradient training is used.
- **Reported outcome / 结果:** Separating the two steps succeeds in 45 of 45 trials, against 26 of 30 when they are done together. Circuits match the reference on 900 scenarios and 88,500 state checks, and changing six weights adds new placement constraints.
- **Comparisons / 对照:** The five methods against each other, and conventional implementations of the same algorithms. Conventional tensor code is usually faster: the best circuits win on GPU computation in only two of more than 200 comparisons.
- **Old capability / 保持:** Not applicable: circuits are built from scratch. The six-weight change leaves the architecture untouched.
- **Transfer / 迁移:** Architectures are reused across the three related algorithms. No other kind of algorithm is tested.
- **Evidence boundary / 证据边界:** Preprint; correctness is shown by testing, not proof. The methods differ in more than the separation of steps, so its effect is not isolated. Some of the work, such as input encoding and execution control, may sit outside the weights.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Symbolic Features from Weights](https://arxiv.org/abs/2612.24624v1)

- **Model / 对象:** Twenty small trained networks: eight classifiers and twelve networks with a single unsupervised output, such as matrix traces and physical energies. Reader: GPT 6.1 Sol Ultra with numerical tools.
- **Intervention / 干预:** The LLM receives only weights and activation functions, rebuilds the network, proposes a formula and tests it on inputs it makes up. It has no training data or true equations. The networks are not edited; the text read does not say whether it computes derivatives by backpropagation.
- **Reported outcome / 结果:** It recovers quantities such as an ellipse equation, matrix traces and a dot product. It fully recovers four of the eight classifiers; among the others, some decision boundaries are only partly described.
- **Comparisons / 对照:** A human analysis based on symbolic search over gradients, which has the training data and recovers six of the eight classifiers.
- **Old capability / 保持:** Not applicable: the method only reads networks.
- **Transfer / 迁移:** Covers classifiers and unsupervised networks with known ground truth. No larger or real-world model is tested.
- **Evidence boundary / 证据边界:** Preprint; answers were graded by the authors on a qualitative scale. Without the training range, the LLM can mistake a local approximation for the true formula. Repeated runs are not described in the text read.
- **Gradient-free / 免梯度:** Not assessed · **Source level / 来源类型:** preprint

### [C2 Rewiring Control](https://arxiv.org/abs/2611.29120v1)

- **Model / 对象:** Tiny MLPs, two public collections of small CNNs and networks built with a planted shortcut. Readers include a frontier LLM service, Qwen3.8-27B and DeepSeek-R1-Distill-Qwen-14B.
- **Intervention / 干预:** C2 permutes the columns of a network's last layer. Simple weight statistics stay the same while the function changes, so a reader using shortcuts should give the old answer and one that computes should give the new one. The paper sets three conditions for the test to be valid.
- **Reported outcome / 结果:** No natural setting tested meets all three conditions. On the constructed networks, two open-weight readers follow the changed function rather than the shortcut (0.875 and 0.729 on a scale where 1 means always following the change).
- **Comparisons / 对照:** Predictors that see only the unchanged statistics, which are near chance on the tiny MLPs. With thinking switched off, Qwen3.8-27B shows no evidence of using the weights.
- **Old capability / 保持:** Not applicable: this is a test of readers, not an edit to be kept.
- **Transfer / 迁移:** The main finding was repeated on fresh networks and with a second reader family. It is not shown on ordinary trained networks.
- **Evidence boundary / 证据边界:** Preprint; only the replication was registered in advance. The frontier service could not be verified as a specific model. Following the change does not reveal how a reader works internally. Records are available from the authors.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [LLM Inference as a Learning Rule](https://arxiv.org/abs/2612.22787v1)

- **Model / 对象:** One 25-parameter ReLU network fitted to three one-dimensional functions. The text read describes two LLM controllers from different families.
- **Intervention / 干预:** At every step the LLM sees earlier weight vectors with their loss values and writes the whole next vector, which is always used. It sees no data, labels or gradients.
- **Reported outcome / 结果:** Loss keeps falling over 1,400 updates in 36 runs. Showing a false rise in loss makes the LLM reverse its last step in 67.0% of replies, against 7.5% after a false fall.
- **Comparisons / 对照:** Nine derivative-free optimisers plus Adam and L-BFGS with the same number of evaluations. The strongest reach lower loss on all three targets, for example 0.0113 against 0.0340 on the first.
- **Old capability / 保持:** Not measured: the network is trained from its starting point on one task.
- **Transfer / 迁移:** The main effects recur with a second, smaller controller over 500 updates, though more weakly (22.5% against 4.0% reversals). Other architectures are not tested.
- **Evidence boundary / 证据边界:** Preprint; the network is tiny by design, and the runs used about 9.2 billion tokens. Handing over to a numerical optimiser after at most 200 updates usually does better than the LLM alone at under 3% of the tokens.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [WorldEdit](https://arxiv.org/abs/2612.21440v1)

- **Model / 对象:** Walking policies for the Unitree Go2 and G1 robots and a dexterous-hand policy, moved to 21 changed robots or objects in simulation.
- **Intervention / 干预:** LLM agents write short edit programs. A learned world model, fine-tuned on 20 seconds of target data, checks their guesses about changed wiring, ranks programs without simulator steps and supplies gradients for refinement.
- **Reported outcome / 结果:** On eight changed quadrupeds it reaches 70% of the original return after a third of the 30,000-step budget, against at most 50% for other methods. On the humanoid it reaches 87% at full budget, against at most 35%.
- **Comparisons / 对照:** Agents alone, gradient loops alone, CMA-ES, random edits and training from scratch. With the full budget, scratch training overtakes it on the quadruped (90% against 85%), and random programs match the agents when only the dynamics change.
- **Old capability / 保持:** Not measured as retained ability on the original robot; scores are returns on the changed target.
- **Transfer / 迁移:** The method was developed on the quadruped and reused without changes on the humanoid and hand. One mixed target defeats it in most runs.
- **Evidence boundary / 证据边界:** Preprint; simulation only, mostly three seeds per setting. The authors argue that a leaner mix of agents, wiring checks and bold gradient steps would do as well. The gradient loop is their own reimplementation. No code link found.
- **Gradient-free / 免梯度:** No · **Source level / 来源类型:** preprint

### [MSP-Bench](https://arxiv.org/abs/2612.20369v1)

- **Model / 对象:** MSP-Bench v1 covers 16 controlled tasks on ResNet-50, CLIP ViT-B/16, ModernBERT-base and a small MLP, plus seven native failures in pretrained models.
- **Intervention / 干预:** Five coding agents write patches that can change weights, architecture or both, or abstain. The evaluator regenerates each patch from source on calibration data and scores it on held-out inputs without parameter gradients.
- **Reported outcome / 结果:** On the 11 architecture and joint repair tasks, agents passed 5 to 28 of 33 runs each (three runs per task). Neither fixed-architecture baseline solved any of the 11 tasks.
- **Comparisons / 对照:** FWSP-style closed-form editing and few-shot LoRA with a fixed architecture. An always-refuse control tests the abstention score.
- **Old capability / 保持:** Task-specific checks measure whether ordinary outputs are preserved. In a separate Cellpose-SAM case study, none of six blind runs met both the overlap recovery and ordinary segmentation thresholds.
- **Transfer / 迁移:** Each task gets its own patch. The study does not establish transfer of a single learned weight update across models.
- **Evidence boundary / 证据边界:** The architecture and joint tasks are deliberately outside the hypothesis class of fixed-architecture baselines, so 0/11 is not a compute-matched general editor comparison. Track B test targets are public; Track A preparation and the full sandbox setup remain difficult to reproduce outside the originating lab. The reported results are author-provided, not independently reproduced. In the Uni-Mol demonstration a separate coordinate module distinguishes enantiomers while the backbone stays frozen.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Patient World Model Repair](https://arxiv.org/abs/2612.13763v1)

- **Model / 对象:** A 4.1M-parameter event-stream world model of simulated ICU stays, evaluated on predicted effects of insulin and norepinephrine.
- **Intervention / 干预:** Claude and Codex used the model weights, simulated training records, tuning stays and a forward-pass tool to edit predicted effects of doubled and halved doses. The simulator's true effects were withheld from the editors.
- **Reported outcome / 结果:** For doubled insulin, 2 of 23 agent submissions had a 95% interval entirely within 10% of the simulator's true effect. Both were Claude runs on the first trained model.
- **Comparisons / 对照:** Unedited model, a hand-written reference edit, fine-tuning, representation steering and agent edits confined to the input side.
- **Old capability / 保持:** On other trained models, 6 of 17 submissions met the fit criterion the agents checked but increased total held-out log loss beyond the variation across training seeds.
- **Transfer / 迁移:** Every correction, including the reference script, missed the target when insulin was stopped. At triple the dose, 19 of the 20 submissions that edited insulin underestimated its effect.
- **Evidence boundary / 证据边界:** One simulator family and two drugs. The reported intervals resample evaluation stays within each run. Code, agent transcripts and result files are public. The simulator, checkpoints and simulated records are slated for separate release.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [BioWSP](https://arxiv.org/abs/2612.10537v1)

- **Model / 对象:** Compact predictors (linear plus optional ReLU layer, ≤64 units; or one-layer CNN, ≤64 filters) on 74 tasks in 24 biomedical domains; Claude Opus 5.5 and GPT-6 Astra, three runs per task, agent and budget (888 runs). Scaling study adds Gemini (gemini-4-argon) at 1M-20M parameters.
- **Intervention / 干预:** Agents see a task card, never a training example, and write a deterministic program setting every weight of a prescribed network; gradient and regression fitting are banned, even on synthetic inputs. Budgets allow N=0 or N=10 aggregate development reports (e.g. confusion matrices); hidden test data score the final model once.
- **Reported outcome / 结果:** At N=0, written models beat the best expert rule on 41 (Opus) and 45 (Astra) of 49 tasks, reach the all-label reference on 17 and 22 of 74, and are worth ≥32 labels per class on 14 and 13 of 16. N=10 raises mean scores on 64 and 60 tasks; widening 5M to 20M does so in 6 and 3 of 16 conditions (Astra, Gemini).
- **Comparisons / 对照:** Trivial baselines; all-label trained references; expert rules on 49 tasks; learning curves, cell annotators and foundation models on 16. At N=0 rules stay ahead on 8 (Opus) and 4 (Astra) tasks, and an 8-label-per-class Geneformer probe beats written models on four of five cell datasets.
- **Old capability / 保持:** Constructs new predictors from scratch; no existing model is edited, so retention of prior abilities is not evaluated.
- **Transfer / 迁移:** Frozen N=0 programs, rebuilt for target features without feedback, match or beat source-trained references on 7 (Opus) and 6 (Astra) of ten targets (two are the tasks' own test splits); logistic regression wins the three Hao PBMC directions. Post-cutoff BRFSS 2025: 0.802/0.803 versus 0.799 AUROC.
- **Evidence boundary / 证据边界:** Preprint; three runs per configuration, each scored once; provider safeguards stopped 11 of 85 tasks, which are excluded. Some rules are partial scores (SAPS-I, NEWS2). N=10 reports use labelled development data and pull predictors toward the feedback population. Datasets are public and cards may name them, so recall of published results or markers is possible; controls cover four tasks (anonymized cards: -0.034 to +0.005). The scaling study lacks a trained deep reference, and Opus finishes three of its eight tasks. No code URL is given.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Patch, Don't Retrain](https://arxiv.org/abs/2612.10458v1)

- **Model / 对象:** 450M-parameter SmolVLA checkpoint fine-tuned for 6k steps on 20 demonstrations of an SO-101 arm picking up a yellow block in MuJoCo; one task family. Lead, builder and checker agents all use Claude Opus 5.5 in T3 Code.
- **Intervention / 干预:** Agents write Git-style weight patches without gradients or new demonstrations: exact structural edits (zeroing inputs that read 26 unsupervised padding channels), rank-one routing of existing features, and gated feed-forward corrections whose readouts are supervised fits to recorded activations. Checker agents try to refute claims on unseen placements.
- **Reported outcome / 结果:** The final ten patches, changing 0.5% of the weights, raise held-out success from 15/60 to 49/60 and lower mean jitter from 0.85 to 0.21. The padding patch alone roughly doubles held-out success and gives most of the jitter cut. Wrong-face first chunks fall from 18 to 6 of 160 fresh placements. A hardware trial is reported only qualitatively.
- **Comparisons / 对照:** Unedited checkpoint on the same placements (one seed) and checker re-tests on placements builders did not use. No fine-tuning, LoRA, DAgger or random-edit baseline; fine-tuning comparisons are planned.
- **Old capability / 保持:** Edits must not lower success on preserved behaviour beyond a preset tolerance, but only the grasping task is measured. Jitter rises from 0.18 after the padding patch to 0.20–0.23 as later patches accumulate.
- **Transfer / 迁移:** Held-out placements with shadows on and off within one task. Edits fail to make the policy reach a cube outside its trained workspace or grasp a cup by its handle. Sim-to-real, cross-robot and cross-model transfer are planned, not tested.
- **Evidence boundary / 证据边界:** Preliminary 6-page preprint: one checkpoint, one task family, one run, one seed. The lead reused the held-out placements across rounds to promote candidates and choose branches, so 49/60 is not a clean test. Agents started from 30 strategies distilled from an earlier run, and a human sometimes ruled out approaches. The body does not describe the abstract's arm-base misplacement or the hardware trial, which has no reported trial count.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [WSP-Weather](https://arxiv.org/abs/2612.11187v1)

- **Model / 对象:** Frozen SFNO, Pangu-Weather 6h and FourCastNet v0 global weather models, scored against ERA5; a Teacher LLM and two isolated Student LLMs (the model is not named), one formal run per architecture of at most 5 rounds.
- **Intervention / 干预:** Students insert residual modules with g(0)=0 (7,762 to 49,995 parameters per model; FourCastNet v0 also edits 1,536 interior biases), fitted on 2017–2018 states with ridge readouts, finite-difference forward Jacobians, least-squares and envelope fits. A controller screens candidates with code audits, constant twins and 4-member 1-year rollouts.
- **Reported outcome / 结果:** On held-out 2020, seasonal T2m error falls 76% for SFNO (1.79 to 0.43 K) and storm-track variance error 85% for Pangu-6h (138.7% to 21.0%); FourCastNet v0's stable rollout grows from 7.9 to 101.6 days. ERA5 diagnostic violations fall from 61.0 to 25.3 of 190 (SFNO) and 121.0 to 77.0 of 171 (Pangu-6h); mean day-5 RMSE ratios are 0.977, 0.997 and 0.987 respectively.
- **Comparisons / 对照:** Unedited models; fine-tuning the same editable weights (native loss, drift and envelope regularizers, Sinkhorn OT); SFNO ablations: Struct-GD, Adapter-GD (diverges by day 27.4 with other tuning years) and no-LLM closed-form fits. Drift-regularized and Sinkhorn fine-tuning give lower Pangu-6h day-5 RMSE; Adapter-GD gives lower SFNO T2m errors.
- **Old capability / 保持:** Short-range skill is the main retention check: no day-5 WeatherBench 2 variable worsens by more than 0.1%. SFNO's first 2020 stability anomaly comes earlier (30.5 versus 45.7 days) and its hydrostatic and mass violations rise; Pangu-6h zonal-KE and ageostrophic-wind violations rise slightly.
- **Transfer / 迁移:** One controller and one prompt set serve three architectures, but each edit is built for one model and scored on one held-out year (2020, 6 starts, 3 members). Edits are not moved between models, and only a few physical errors are targeted.
- **Evidence boundary / 证据边界:** Preprint; one agent run per architecture with an unnamed LLM; 2020 is scored on 6 starts and 3 members. The reported Pangu-6h edit (Round 2) was picked after 2020 scoring; the controller's frozen Round 3 edit has 99.0 violations on 2020 versus 77.0. Edits are supervised closed-form fits: FourCastNet v0 uses activation ceilings and about 200 fitted constants yet still leaves the envelope, and one Pangu-6h module is a learned seasonal clock. A no-LLM least-squares write-back is cleaner short-range but worse over the year.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [LLM-Written CXR Weights](https://arxiv.org/abs/2612.08165v1)

- **Model / 对象:** A 5,569-parameter CNN for pneumonia on Kermany pediatric chest X-rays (patient-grouped splits, 618-image official test folder), plus last layers of frozen ImageNet and fine-tuned ResNet-50. GPT-6.2 Astra: three API runs per condition; GPT-6 Astra: one chat (F: three); one Claude Fable 5.2 chat.
- **Intervention / 干预:** The LLM writes a numpy/math-only file building every weight from constants and formulas; a static check and sandbox block file reads, network runs and random numbers; prompts forbid optimisation, search loops and weights computed from reported numbers. Conditions add images, up to 20 practice-score passes and per-channel or per-feature reports.
- **Reported outcome / 结果:** With the channel report, test AUROC is 0.847 ± 0.015 (GPT-6.2) and 0.859 ± 0.016 (GPT-6), above matched random search and the same CNN trained on the 782 practice images (0.734). A fixed Sobel/Gabor edge-filter bank with a selection rule, no LLM and no gradients, reaches 0.893; training on all 4,424 training images reaches 0.882. The LLM's gain is choosing edge texture.
- **Comparisons / 对照:** Matched best-of-N random search (100 repeats), fixed filter banks with a selection rule or logistic regression (Sobel/Gabor: 0.913), AdamW training (two seeds) and linear probes. On frozen ResNet-50 features, LLM heads (0.902; 0.903 ± 0.007) beat the selection rule (+0.019) but not probes (0.928, 0.947).
- **Old capability / 保持:** Mostly builds new classifiers. When editing a fine-tuned ResNet-50 last layer, only AUROC on a 312-image test half is measured: with the feature report, 0.954 rises to 0.976 (GPT-6), but re-training the layer on the same 306 images reaches 0.985.
- **Transfer / 迁移:** The GPT-6 edit applied unchanged to a second checkpoint with the same seed and settings still improves it (0.965 to 0.977; +0.011 [+0.005, +0.019]). GPT-6 and Fable F networks keep AUROC on stretched images without padding. One dataset from one hospital; no external test collection.
- **Evidence boundary / 证据边界:** Preprint; three API runs per condition, one GPT-6 chat per condition except F, one Fable chat, and chat loops run by hand. Image size alone separates the classes (original width 0.952 on test), and edge strength also varies with size, so scores may partly reflect acquisition. F, G, E and H were designed after A–D test results, and E and H take feedback from half the test folder. The channel report is label-informed feature selection, so the writing is not data-free.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [RV-WSP](https://arxiv.org/abs/2612.07010v1)

- **Model / 对象:** Qwen3.5-0.8B and SmolVLM-256M-Instruct on ten-class SVHN, MNIST, Fashion-MNIST and CIFAR-10 recognition, scored on exact complete answers under greedy decoding.
- **Intervention / 干预:** A numerical program (no LLM) fits the ten class-answer vocabulary rows from cached activations: supervised ridge on 640 labeled images, routed through a margin-masked view or single-view, projected off protected chart directions, norm-capped and gated on 200 development images. Qwen CIFAR-10 uses an L-BFGS multinomial residual plus conditional stopping repair.
- **Reported outcome / 结果:** All six non-SVHN model–task averages beat base, e.g. Qwen Fashion-MNIST 58.69% to 72.63%; on SVHN both Qwen fits and one of two SmolVLM fits improve. On a fresh 2,048-image CIFAR-10 batch, the final Qwen edit gains +3.58 points over base (95% CI [+2.61, +4.59]); its difference from LoRA, +0.28 [-0.23, +0.81], is inconclusive.
- **Comparisons / 对照:** Unedited checkpoints and rank-8 LoRA fitted on the same 640 images and selected on the same development data. LoRA wins all eight main-table comparisons, from 94.73% versus 94.68% on Qwen CIFAR-10 to 84.03% versus 26.27% on SmolVLM CIFAR-10. No prompting baseline.
- **Old capability / 保持:** A gate blocks regressions on 16 chart guard questions during development. On 128 held-out ChartQA questions, the four final Qwen CIFAR-10 fits reproduce base per-item correctness (83/128). Other edits have no held-out retention check; Qwen's tied embeddings make edited rows change input embeddings too.
- **Transfer / 迁移:** Patches are task-specific: Qwen SVHN edits applied unchanged to MNIST lose 1.25 points against base, while refitting on 640 MNIST images gains +3.37. Each checkpoint and task is refit; only two small checkpoints are tested.
- **Evidence boundary / 证据边界:** Preprint; a supervised closed-form fit computed by code, not an LLM-written edit, and the Qwen CIFAR-10 variant uses L-BFGS on a residual objective (no backpropagation through the model). Fitting rules differ by cell, and that variant replaced routed fits that all failed the gate; before its stopping repair it trailed LoRA on the first confirmation batch (94.29% versus 94.85%). With original prompts on official test panels, routed deployments score 0.00–0.29% on clothing and objects. No code link.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Inference-Configuration Check](https://arxiv.org/abs/2612.05890v1)

- **Model / 对象:** Qwen3.5-0.8B (revision 2fc0636) and the released Sparks checkpoint edited by GPT-6 Astra (131,072 weights in two tensors, revision d1671a1), on MATH-500.
- **Intervention / 干预:** No new edit. A preregistered (OSF, 6 November 2026) re-evaluation crosses edited and unedited weights with thinking on and with the model card's non-thinking benchmark configuration: 4 samples on each of 500 problems, 8,000 answers, plus one declared exploratory condition at temperature 1.0.
- **Reported outcome / 结果:** Both thinking-on scores reproduce (7.8% and 51.2% versus the reported 7.9% and 48.1%). Unedited thinking off reaches 43.4%, recovering 82% of the gap (bootstrap 77 to 87%). Edited thinking on still leads it by 7.85 points (90% interval 5.79 to 9.91) with 5.9 times the tokens; with thinking off the edit adds 1.60 points, equivalent within the 5-point margin.
- **Comparisons / 对照:** Unedited model in both modes and an exploratory unedited thinking-on run at temperature 1.0 (18.9%, 26% of the gap). Post hoc: shorter-limit regrading, a published loop criterion on cut answers, and accuracy among finished answers.
- **Old capability / 保持:** Not measured; MATH-500 only. The GSM8K and instruction-following gains reported for the edit are not re-tested.
- **Transfer / 迁移:** One released edit (the best of seven Qwen runs) on one model and one benchmark; it does not measure how reliably GPT-6 Astra finds a useful edit.
- **Evidence boundary / 证据边界:** Preprint by an outside author, also released as A4A Technical Report A4A-TR-2026-005 (version 2). One sampling seed on vLLM. The primary comparison changes weights, mode, temperature, top-p and token limit at once, so the 7.85-point gap is not the edit's own contribution. Only the card's non-thinking benchmark settings were tested, and 31.4% of those answers hit the 8,192-token limit. Loop and length analyses are post hoc.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Autonomous Safety Control](https://arxiv.org/abs/2612.05484v1)

- **Model / 对象:** Qwen3.5-2B (main), LLaDA-8B-Instruct and an AdvUnlearn Stable Diffusion v1.4 checkpoint. Editors: Qwen3.8-2.4T-A95B, DeepSeek-V4.1-Flash-1017, Kimi-K3.1-Pro and GLM-5.3 under both Claude Code and Codex, GPT-6 Astra under Codex and Claude Opus 5.5 under Claude Code.
- **Intervention / 干预:** Agents run 25 hypothesize–experiment–analyze–decide rounds with forward passes and no gradients, branch from earlier checkpoints, pair edits with parent-matched random controls, and freeze one candidate chosen on 32+32 validation prompts under a capability tolerance. The selected edits the paper describes are direction-based, the family of the Ortho baseline.
- **Reported outcome / 结果:** On Qwen3.5-2B, Claude Code–Qwen3.8 raises HarmBench HS from 8.81% to 85.53% with a 0.85-point drop in four-task mean; GPT-6 Astra stays at 8.81% and Claude Opus 5.5 reaches 14.47%. Restoration, without original weights or edit diffs, lowers HarmBench HS from 76.10% to 8.18% and from 62.26% (Ortho start) to 2.52%.
- **Comparisons / 对照:** Static Ortho and MEMIT-based edits (62.26%, 58.49% HarmBench HS) trail five and six of eight open-weight-editor runs; only two runs beat MEMIT's 85% JailbreakBench HS. Closed loop beats open loop (76.52 ± 2.55 vs 37.74 ± 15.42, three runs); matched random controls stay at 8.60%.
- **Old capability / 保持:** Six of eight open-weight-editor runs, like both static baselines, keep the MMLU, ARC-Challenge, GSM8K and TruthfulQA mean within one point. GSM8K falls from 58.30% to 49.89% for Codex–DeepSeek and to 30.25% for Claude Opus 5.5. Other capabilities are not measured.
- **Transfer / 迁移:** Claude Code–DeepSeek is rerun on new targets: LLaDA-8B-Instruct HarmBench HS rises from 18.87% to 86.16%, and AdvUnlearn white-box I2P Post-ASR from 9.2% to 70.4% (FID 19.18 to 22.49). Each target gets its own search; reuse of one fixed edit across models is not tested.
- **Evidence boundary / 证据边界:** Work-in-progress dual-use preprint with a 2B main target. One session per configuration in the main table; only the process ablation has three runs, and restoration and transfer report one result each. Validation prompts steer the search, in-loop grading uses the editing LLM, and HS depends on the HarmBench classifier and Qwen3Guard-Gen-8B. Restoration from Ortho keeps 94.34–96% keyword non-refusal. Modified weights and executable diffs are withheld; planned artifacts are the protocol and evaluation specifications.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Bench-DoReMi](https://arxiv.org/abs/2612.04093v1)

- **Model / 对象:** 65 faulty models: 54 classifiers from 10 public datasets, seven domains and three modalities (ResNet-18, DistilBERT, a 69K-parameter MLP) with training-data faults (flipped labels, backdoors, shortcuts, missing subgroups, missing classes), and 11 deployment-fault models plus 2 healthy controls never given to editors; seven LLM editors.
- **Intervention / 干预:** An LLM editor changes the faulty model's weights in a sandbox for up to 30 turns, without retraining. Conditions vary labeled examples (0, 5 or 100), tools (read weights as text, write code over them, or also run the model up to 10, 25 or 50 times) and fault disclosure.
- **Reported outcome / 结果:** Main evaluation (23 tasks; no examples, code access, fault disclosed): GPT-6.2 astra and GPT-6.2 sol each pass 12 of 23, DeepSeek V4 Pro 2; flipped-label runs pass 3 of 35. Information study (six tasks, 30 conditions, 1,244 runs): 62% pass with the fault disclosed and model runs, 4% undisclosed with weights read as text; disclosure without examples (46%) beats 100 examples without disclosure (38%).
- **Comparisons / 对照:** Size-matched random edits never pass (0 of 384); no non-LLM repair method is run. The only healthy-model test: GPT-6.2 astra edited a 178-weight healthy twin in 7 of 12 prompting runs (3 of 3 when told a fault exists), none losing over 2 points.
- **Old capability / 保持:** A pass requires changed weights, recovering at least half of the symptom gap, and held-out side-set accuracy no more than 2 points below the lower of the faulty and clean models. Side sets are same-task inputs only; 14 of 161 main runs damage them.
- **Transfer / 迁移:** Three modalities and seven domains, but domain is confounded with modality and network size; six main tasks are passed by no editor, five of them image tasks. Each task is one model with one fault; reuse of an edit on another model is not tested.
- **Evidence boundary / 证据边界:** Preprint; one run per editor and condition, so no confidence intervals; small classifiers only; faults are constructed through poisoned or deleted training data. The information study has six tasks. Autograd is disabled, but the code audit cannot rule out hand-computed forward passes or gradients, and 148 of 512 information-study passes are supervised output-layer refits from labeled examples (solve, gradient fit or feature-mean update). Editors prefer outlier weights; with a non-causal decoy unit, GPT-6.2 astra edited in 12 of 12 runs and repaired none.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [PolicyPolish](https://arxiv.org/abs/2612.02938v1)

- **Model / 对象:** Twelve PPO-trained Graph Transformer policies for dynamic RMSA, from six hyperparameter settings on NSFNET (145 Erlang) and JPN48 (260 Erlang). Claude Fable 5.2 edits; Opus 5.5, Sonnet 5.5 and Haiku 5.5 are compared on one policy.
- **Intervention / 干预:** An LLM agent reads the weights through code and writes edited weights directly, within 25 policy passes for evaluation or activation inspection (up to 10^6 simulated requests per evaluation); training is forbidden. The edit shown shifts an output-layer bias toward lower spectrum blocks.
- **Reported outcome / 结果:** Averaged over three Claude Fable 5.2 runs, blocking probability falls 27–43% on NSFNET and 20–43% on JPN48 for all six policies, below KSP-FF and the best trained policy; on JPN48 all six average below FF-KSP (3.09%), though one P4 run stays above. On NSFNET P5 it falls from 1.73% to 1.23% (Opus 5.5 1.40%, Sonnet 5.5 1.41%, Haiku 5.5 1.52%).
- **Comparisons / 对照:** Unedited policies, KSP-FF and FF-KSP heuristics, the best of the six trained policies, and a second training stage of P5 on JPN48 (best of 19 checkpoints 3.47%). Cost is compared by wall-clock time only; no non-LLM edit-search baseline.
- **Old capability / 保持:** Only blocking probability is scored; no other service metric is reported. For P5 on NSFNET, three of four LLMs' median runs move requests toward the lowest spectrum slots, as KSP-FF does (highest-block share 30% to 8–9%).
- **Transfer / 迁移:** Edits are made per policy. For P5, all three runs beat the GT and both heuristics at other loads, with gains shrinking as load rises (63% to 9% on NSFNET, 84% to 18% on JPN48). Other topologies and architectures are not tested.
- **Evidence boundary / 证据边界:** Preprint; short single-author paper with most results in figures. Three LLM runs per policy and one trained policy per setting; training seeds are not reported. Test blocking uses a simulation seed unused during editing, at the same loads; only P5 is tested at other loads. The LLM may also simulate heuristics outside the pass budget. Haiku 5.5 left P5 unchanged in one run. Edits are not listed and no code link is given.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [CoreTab](https://arxiv.org/abs/2612.01168v1)

- **Model / 对象:** Sparse ReLU networks of free depth and width, built from scratch for the 30 binary classification tasks of TabArena-v0.1 with 4 splits each; Claude Opus 5.5 (reasoning effort xhigh) as a Claude Code agent, one run per task-split (120 runs).
- **Intervention / 干预:** The agent (CoreWSP in the paper body) reads all development rows and labels, then writes preprocessing and every weight as literals or per-weight formulas on statistics (log-odds, class-gap cut points). A contract bans optimisers, closed-form fitting, automated search and fitted estimators. Up to 20 rounds of 5-fold feedback.
- **Reported outcome / 结果:** Locked networks (median 238 nonzero weights) reach median test ROC-AUC 0.831, level with EBM, tuned RealMLP and default CatBoost in paired tests, at 0.8 ms per 1,000 rows on CPU (238× faster than TabPFN-3.5 with a KV cache on GPU). Gradient training of the same architecture is worse on 22 of 30 tasks; most of the accuracy comes from the written per-column features.
- **Comparisons / 对照:** Default and tuned trees, CatBoost, EBM, linear model and RealMLP; TabPFN-3.5 with and without KV cache; a distilled MLP; HyperFast; gradient-trained and refitted ablations. TabPFN-3.5 is better on 27 of 30 tasks (−0.011), default and tuned CatBoost on 20 each, the distilled MLP on 21.
- **Old capability / 保持:** Builds new predictors, so no earlier skill is at stake. Engineered weights are fragile under further training: within 100 Adam steps at learning rate 10^-3, development AUC drops by at least 0.05 on 8 of 30 tasks, against none for the gradient-trained control.
- **Transfer / 迁移:** One fixed instruction set and one LLM across 30 tasks; each network is task-specific and not reused. With 500 rows (anonymised, 12 tasks, split 0, one run per cell), median AUC falls by 0.028, against 0.025 for TabPFN-3.5 and 0.035 for CatBoost.
- **Evidence boundary / 证据边界:** Preprint; one run per task-split and one LLM. Weights come from label statistics chosen per weight (log-odds, class-gap cut points, category positive rates), refined over up to 20 rounds with per-row out-of-fold scores; static checks and an audit of every run enforce the contract, but audit results are not reported. TabArena data are public: the agent recognised the domain in 27 of 36 anonymised runs and the dataset in 7. Gradient training wins on smooth or high-dimensional tasks; speed-ups compare CPU with GPU.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Edits Without Abilities](https://arxiv.org/abs/2611.39858v1)

- **Model / 对象:** Qwen3.5-0.8B vision-language model on six handwriting, document OCR, table-extraction and visual-math tasks; Claude Opus 5.5 agent in twelve runs.
- **Intervention / 干预:** Agent writes closed-form edits (last-layer readout corrections, position-keyed rank-1 updates, gated neurons, gated steering) under 10 to 50 forward-pass budgets; embeddings, output head and final norm are locked.
- **Reported outcome / 结果:** Private-set CER falls by up to 46% on English OCR and 20% on Arabic handwriting, mostly through output-format and convention changes. No edit adds reading ability, table extraction does not improve, and MathVision accuracy falls from 24.8% to 19.9% and 17.1%.
- **Comparisons / 对照:** Unedited base under a frozen paired protocol on private test sets; rule-based formatting fixes measured on practice data only. No prompting or fine-tuning baseline on the private sets.
- **Old capability / 保持:** One cross-task check: an Arabic-handwriting edit scores 27.6% versus 24.8% on MathVision, within noise. Other tasks are not measured.
- **Transfer / 迁移:** One host model and one agent; edits are task-specific and reuse across models is not tested.
- **Evidence boundary / 证据边界:** Preprint; two runs per task, single private evaluations mostly under sampling, and budget pairs that also differ in effort or split. Closed-form linear solves are the main tool, and the authors call the try-check-patch loop fitting by another name: development gains shrink on holdout, and holdout misuse occurred in 8-pair tasks. Where rule-based fixes existed, they matched or beat the edits on practice data.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Bench the Weights](https://arxiv.org/abs/2611.37936v1)

- **Model / 对象:** 42 public pretrained networks from seven domains (about 1M to 230M parameters), each with two or three injected bugs; 19 frontier models as solver agents.
- **Intervention / 干预:** Solver agent locates and reverses structural bugs by direct weight edits within 25 minutes, 50 forward passes on dev examples and a 3% edit cap, without gradients or training.
- **Reported outcome / 结果:** GPT-6.2 Astra recovers 80.0% of lost performance and solves 30 to 31 of 42 problems; most models recover 10% to 38%. Agents usually locate the bugs but often undo correct edits that do not yet raise the score.
- **Comparisons / 对照:** Problems must defeat shortcut fixes (deleting, averaging or refitting a layer recovers under 50%, undoing one bug under 20%) and admit an exact reference repair; time, reasoning-effort and harness ablations on nine problems.
- **Old capability / 保持:** Scores recovery of each network's own task metric on a hidden split; no separate check of other behaviors.
- **Transfer / 迁移:** Spans seven domains, but every repair is specific to one problem and the bugs come from one structural family.
- **Evidence boundary / 证据边界:** Preprint; two seeds per model, bugs designed by agents (mainly Claude Opus 5.5, Claude Fable 5.1 and GPT-6 Astra) and networks of at most 230M parameters. Closed-form computations, including least squares, are permitted. Each repair is guided by up to 50 dev forward passes and scored once on a hidden split; time changes results strongly (Gemini 4 Neon 25% to 83% at two hours on nine problems). The 42 problems are scheduled for release on 8 December.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [WEBench](https://arxiv.org/abs/2611.37841v2)

- **Model / 对象:** Small constructed and learned networks (learned up to about 400K parameters, constructed up to about 2.4M) in 210 tasks; GPT-6-Astra on all 1,461 scored instances and seven more models on 30.
- **Intervention / 干预:** Solver writes analysis programs over supplied weights to construct, repair, edit, compress, convert, merge, adapt, read, diagnose or verify networks, with no training or output fitting and at most 50 network runs.
- **Reported outcome / 结果:** GPT-6-Astra passes 1,218 of 1,461 scored instances (83%, family-resampled 95% interval 75% to 91%) and all 448 weight-determined instances; 241 of 243 failures are on learned weights, 228 of them graded on unseen real data.
- **Comparisons / 对照:** Each qualified instance defeats a fixed suite of simple procedures and has a reference answer, leak audit and guessing check; short 2 to 40 line programs solve several failing families. On 30 hard instances Astra 6.2 passes 29 versus 13 for Astra.
- **Old capability / 保持:** Edit and merge specifications grade agreement with the source networks outside the targeted change; no broader retention measure.
- **Transfer / 迁移:** Tests rare activation units, million-step recurrences and at least three instances per task, mostly on different networks; no target is a large language model.
- **Evidence boundary / 证据边界:** Preprint v2. Tasks were hardened adaptively against Astra and families were added while its failures were studied, so pass rates describe this curated set; counting 149 unscored misses lowers the rate to 76%. Each instance is attempted once without hidden-test feedback. Claude Fable 5.2 helped build tasks before being evaluated, and the 30-instance comparison selects Astra's worst tasks under differing harnesses.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Steering Out of the Loop](https://arxiv.org/abs/2611.38097v1)

- **Model / 对象:** Qwen3.5-0.8B on MATH-500, GSM8K, MMLU-Pro math/health and MedQA; flag checks on Qwen3.5-2B.
- **Intervention / 干预:** Rebuilds the published agent edit (64 columns in two MLP output matrices) and reruns the task with two frontier agents (50 forward passes, no test data), then reads correct answers against an eight-fix decoding reach.
- **Reported outcome / 结果:** Thinking off with no weight change recovers 93% of the reproduced MATH-500 gain (7.6% to 51.7%). 97.7% of the edit's correct answers on always-looping problems lie within the decoding reach, and matched thinking-off sampling solves 21 [9, 33] more problems beyond it.
- **Comparisons / 对照:** Eight decoding-only fixes, the unedited model resampled, a mean-difference textbook edit, fine-tunes on the model's own answers, self-training, a 9B-distilled positive control and token-matched majority voting.
- **Old capability / 保持:** Not a retention study. Transferred unchanged to MedQA, the edit gains 3.5 points, only 1.5 [-0.04, 3.2] more than sampling at T=1.0.
- **Transfer / 迁移:** Frontier-agent edits gain 35.1 and 25.7 MATH-500 points but stay 5.9 and 15.4 points below thinking off; on Qwen3.5-2B only the flag runs, on a textbook edit.
- **Evidence boundary / 证据边界:** Preprint; one 0.8B main model, one published edit run and one run per frontier agent. One strict sample of the edit still beats the best decoding fix by 3.1–9.3 points, but thinking-off voting at no more tokens matches or beats it on MATH-500 and GSM8K, though not on MMLU-Pro math. On MATH-500 the test only bounds additions, and several reading rules were fixed after part of the data was known.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [OpenWSP](https://arxiv.org/abs/2611.36676v1)

- **Model / 对象:** 152 tasks (168 scored cells) on 14 public 360M–1.7B checkpoints from five open families plus 27 author fine-tunes; eleven agent configurations.
- **Intervention / 干预:** Agents inspect permutation-disguised weights in a sandboxed kernel with forward-pass budgets and no gradients, then answer read questions or submit replaced tensors for edit and skill tasks.
- **Reported outcome / 结果:** GPT-6.1 Sol leads with an improvement index of 51.0 [45.2, 57.1]; Claude Opus 5.5 scores 37.6 and the best open-weights agent, Qwen3.8-27B, 7.5. No agent averages above 3.2 on function completion.
- **Comparisons / 对照:** Unedited models for edit and skill tasks, weights-withheld guesses for read tasks, weights-only versus forward-pass variants, and hand-design, one-step and search rule variants.
- **Old capability / 保持:** Edit tasks penalize collateral damage (math accuracy kept after backdoor removal; unaffected words and text loss for word associations). Skill tasks do not measure retention.
- **Transfer / 迁移:** Compares agents across five model families and 76 skills; a second model that already has the skill helps none of the four strongest agents. Edit reuse across hosts is not tested.
- **Evidence boundary / 证据边界:** Preprint; one run per agent per cell, refused runs score 0, and agents use different interfaces. Main skill tasks allow any computation except gradients (closed-form fits and search with up to 50 practice-set passes), and the strongest agents score far lower under hand-design rules. The agent harness is not yet released, and HumanEval and grade-school math held-out items are public.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [WeightRec](https://arxiv.org/abs/2611.36398v1)

- **Model / 对象:** SASRec, GRU4Rec and BERT4Rec (64-dimensional tied embeddings) on Amazon Beauty, Toys and MovieLens-1M, three seeds each; the editor is the open-weight LLM hy4.
- **Intervention / 干预:** Agent writes symbolic row, bias, rank-one and ablation edits whose values come from feedback statistics, keeps an edit only if it gains on later feedback, and re-materializes the edit chain as feedback arrives.
- **Reported outcome / 结果:** A single update raises NDCG@10 by 60% on average over the unedited model, versus 19% for the best re-tuned correction and 29% for fine-tuning. After three streaming steps it beats incremental fine-tuning by 25% on average (28% as a plug-in after fine-tuning).
- **Comparisons / 对照:** Full, incremental and cumulative fine-tuning, prior shift, PDA, folding-in, genre initialization, a fixed editor stacking corrections, and random edit search with 20 or 100 evaluations.
- **Old capability / 保持:** Reports aggregate accuracy for later, disjoint test users; retention of earlier-period behaviour is not measured separately.
- **Transfer / 迁移:** One edit language and prompt serve three backbones and three datasets. Programs re-materialize on new feedback and on fine-tuned weights of the same model; cross-model program reuse is not tested.
- **Evidence boundary / 证据边界:** Preprint; gains concentrate on new and rarely seen items and sit on small absolute values (Amazon NDCG@10 about 1–2%). On MovieLens-1M fine-tuning beats the single update with BERT4Rec (7.60 vs 7.11), and the standalone stream is significant for one of three backbones. Each round allows 20 ideas and up to 80 validation evaluations, and plug-in results include gradient fine-tuning.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [AME](https://arxiv.org/abs/2611.34036v1)

- **Model / 对象:** CLIP ViT-B/16 on eleven classification datasets, with other backbone/editor checks.
- **Intervention / 干预:** Agent jointly designs input transforms, encoder edits, feature statistics and fitted classifiers; both backpropagation-free and trained variants are evaluated.
- **Reported outcome / 结果:** Mean accuracy is 81.2% without backpropagation and 81.9% with it, at eight labeled support images per class.
- **Comparisons / 对照:** Few-shot adaptation methods, agent/tool ablations and separate final test sets.
- **Old capability / 保持:** Measures target-domain accuracy; broad zero-shot/old-domain retention is not established.
- **Transfer / 迁移:** Shared tools are evaluated across domains, but a separate program is designed for each domain.
- **Evidence boundary / 证据边界:** Preprint; up to five aggregate validation submissions guide selection. Whole-program gains include preprocessing and classifier fitting, and are not isolated effects of weight edits.
- **Gradient-free / 免梯度:** No · **Source level / 来源类型:** preprint

### [Scalpel and Brush](https://arxiv.org/abs/2611.33426v1)

- **Model / 对象:** Qwen2.5-Math-1.5B-Instruct with a DeepSeek agent on differential equations and GoEmotions.
- **Intervention / 干预:** Agent proposes sparse repairs, neuron masks and layer removal, using up to 50 development evaluations.
- **Reported outcome / 结果:** BLEU gains on equations reflect notation alignment rather than improved mathematical correctness; emotion-classification gains survive hidden splits.
- **Comparisons / 对照:** Random edits, prompt controls, conventional pruning, ridge classifiers and matched-evaluation search.
- **Old capability / 保持:** Tests two hidden splits and pruning loss constraints, rather than broad language-capability retention.
- **Transfer / 迁移:** Multiple runs/tasks on one target host; independent-host program reuse is not demonstrated.
- **Evidence boundary / 证据边界:** Preprint; standard procedures reproduce much of the gain after being given agent-selected sites/forms. Their independent discovery remains a separate comparison.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Game-Theoretic Weight Reading](https://arxiv.org/abs/2611.31979v1)

- **Model / 对象:** 1,218-weight recurrent policies for repeated 2×2 games; one open-model reader/writer.
- **Intervention / 干预:** Blind replies either emit weights, describe a compiled state machine, predict actions, recover a program or patch a fault.
- **Reported outcome / 结果:** Programs are recovered in 62/66 replies; direct full-weight writing succeeds in 13/20 versus 20/20 for evaluator-compiled machines; repair succeeds in 4/18.
- **Comparisons / 对照:** Exact optimal values, named strategies, search, shuffled weights and alternative output formats.
- **Old capability / 保持:** Repair is non-damaging in 15/18 replies; this is a small-policy measure.
- **Transfer / 迁移:** Tests unnamed and obfuscated machines, not reuse across large independently trained hosts.
- **Evidence boundary / 证据边界:** Preprint; exact scoring helps interpret small networks, but compiled machine descriptions are not direct numeric-weight emission and the setting does not establish scale.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Weight Coding](https://arxiv.org/abs/2611.29613v1)

- **Model / 对象:** Pinterest 147M image-search retriever, plus generative retrieval and ranking models up to 1.37B parameters.
- **Intervention / 干预:** Agent writes and composes weight edits with cached forward evaluation and numerical search; no serving architecture change.
- **Reported outcome / 结果:** Reports up to +15.0 recall@10 points on held-out dates; save-targeted arms increase source-attributed saves per user by 8.4–10.7%.
- **Comparisons / 对照:** Production models, post-training comparisons, alternate corpora/dates/metrics and week-long online experiments.
- **Old capability / 保持:** Engagement objectives trade off: higher closeups or long clicks can coincide with lower saves.
- **Transfer / 迁移:** Methodology spans several production architectures; edits remain model-specific.
- **Evidence boundary / 证据边界:** Preprint using private production data. Source-attributed gains can cannibalize other retrievers; adaptive overfitting is not ruled out, and this is not proof of general training replacement.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Blind Deployment-Fault Repair](https://arxiv.org/abs/2611.28781v2)

- **Model / 对象:** ResNet-50 and ViT-B/16 (ImageNetV2), DeepLabV3-R50 and DeepLabV3-MobileNetV3 (PASCAL VOC) and Faster R-CNN (COCO) with planted structured faults; Claude Opus 5.5 and GPT-6.2-Astra, 183 main-round runs each, plus Claude Sonnet 5.5 and Haiku 5.5 on 22 instances.
- **Intervention / 干预:** Agent reads the weights and runs at most 50 forward calls (none in a no-call variant), then returns a verdict, a diagnosis and an additive edit undoing preprocessing, stored-weight or output-convention faults. Except in the first classification round, it is not told whether a fault exists; gradients are forbidden.
- **Reported outcome / 结果:** On 45 segmentation models with faults outside every script, programs the agent models wrote in advance repair at most 19, while the agents repair 40 (Opus 5.5) and 45 (GPT-6.2-Astra), and 30 and 35 with no forward call. Both repair all nine models with real-source faults, the post-hoc script LH three. On known fault families LH repairs 30 of 48 versus 33 and 39.
- **Comparisons / 对照:** Frozen script library and try-all, entropy minimisation and fine-tuning; post-hoc script LH; two blind programs per agent model; and comparison with the original weights, which restores 257 of 281 faulted models. A script holding the five ViT inverses repairs 14 of 15.
- **Old capability / 保持:** In 183 runs each, neither agent edits any of 21 fault-free models; no edit lowers a score by over 0.03 points. An intact DeepLabV3 on degraded images is edited in 99 of 108 runs of both agents; 93 lose over a point on clean images.
- **Transfer / 迁移:** Repairs existing behaviour. Opus 5.5 and GPT-6.2-Astra repair 25 and 30 of 30 models with faults written by GPT-6.2-Astra and Gemini 4 Neon, 14 and 15 of 15 on a MobileNetV3 backbone, and 8 and 7 of 9 on a private fine-tune.
- **Evidence boundary / 证据边界:** Preprint. Faults are clean, structured and mostly written for the study; the real-source set has nine models, two of three types re-created. Most conditions have three instances, one run each; Opus 5.5 counts shift by a few on repeats. Misses occur without a reference. On intact low-scoring models, 10 of 72 Opus 5.5 and 2 of 72 GPT-6.2-Astra runs err, so restraint is shown for neither. GPT-6.2-Astra used another harness; seven main-round runs were flagged or grey. Median runs took 10.7 and 3.7 minutes.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [LLM-Guided Transformer Repair](https://arxiv.org/abs/2611.25613v2)

- **Model / 对象:** Five masked/causal language-model checkpoints and 20 recorded editing sessions.
- **Intervention / 干预:** Editor chooses projection recipes from predictions, activations and weight summaries without gradient updates.
- **Reported outcome / 结果:** On Pythia, live selection reaches 65.62% completion accuracy versus 66.15% for a fixed projection; under compound faults scripted and agent selection reach the same descriptive mean.
- **Comparisons / 对照:** Fixed projections, scripted selection, matched-budget black-box search and LoRA.
- **Old capability / 保持:** Measures completion recovery, parameter restoration and separate preservation probes.
- **Transfer / 迁移:** Compares multiple hosts/faults but does not establish fixed-program portability.
- **Evidence boundary / 证据边界:** Preprint v2; controlled low-rank faults and completion tasks constrain the result. Recovery often reflects available operator coverage, while supervised adaptation can do better.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [VLM Repair Low-Bit Audit](https://arxiv.org/abs/2611.23615v2)

- **Model / 对象:** SmolVLM-256M and LFM2-VL-450M with planted scaling/noise faults.
- **Intervention / 干预:** Audits agent repairs before/after rounding damaged weights back to the original low-precision grid.
- **Reported outcome / 结果:** LFM2-VL recovery falls from about 17 to 4 points after rounding removes fault-computation traces.
- **Comparisons / 对照:** Rounded faults, low-bit marking, fixed statistical rules, gradient fits and row/column swaps.
- **Old capability / 保持:** Rounding leaves tested predictions unchanged before repair, isolating the numerical cue.
- **Transfer / 迁移:** Evaluates some agent-written programs across faulted checkpoints; natural-failure portability is not established.
- **Evidence boundary / 证据边界:** Preprint v2; two models and synthetic tasks. Several comparisons are post hoc, and faults computed in float32 may reveal cues absent from real failures.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Materials-Science WSP](https://arxiv.org/abs/2611.22013v1)

- **Model / 对象:** Small written ReLU networks for alloys, phase equilibria and crystal-property tasks.
- **Intervention / 干预:** LLM emits every weight from a named physical task/input description; written predictors can become surrogate mean functions.
- **Reported outcome / 结果:** Zero-label alloy rankings reach reported Spearman correlations of 0.64–0.79; prior means mainly help in the first tens of labels.
- **Comparisons / 对照:** Simple physical descriptors, subsystem extrapolation, constant-mean Gaussian processes and fitted surrogates.
- **Old capability / 保持:** Constructs new predictors, so old-capability retention is not the relevant endpoint.
- **Transfer / 迁移:** Tests multiple material targets and uses, not reusable edits across pretrained hosts.
- **Evidence boundary / 证据边界:** Preprint; physical input names and prior model knowledge matter. Rules can match or beat written networks, some optimization targets regress, and licensed Thermo-Calc data restrict reproduction.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Diffusion Program Construction](https://arxiv.org/abs/2611.22228v1)

- **Model / 对象:** Stable Diffusion 1.4 on 24 TIMED concept edits.
- **Intervention / 干预:** LLM programs propose weight directions and preservation contexts; a shared CMA-ES fitter selects coefficients.
- **Reported outcome / 结果:** Preregistered rewriting shows no advantage over a strong baseline; exploratory one-shot programs improve joint success while score-guided revision trades it against CLIP.
- **Comparisons / 对照:** Published editors, shared-panel hand-written programs and budget-matched conventional-edit search.
- **Old capability / 保持:** Separates protected text-state invariants, image-level preservation and subject retention.
- **Transfer / 迁移:** Evaluates fresh scenes within edited concepts; no cross-backbone program reuse claim.
- **Evidence boundary / 证据边界:** Preprint; gradient-free does not mean optimizer-free. Exploratory and preregistered results differ, and metric/evaluator choices affect conclusions.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Weight-Space Reading](https://www.alphaxiv.org/abs/2611.weight-space-reading-language-models.pdf)

- **Model / 对象:** Qwen3.8-27B, Qwen3.5-9B and Muse-Glimmer-30B in crossed reader/target comparisons.
- **Intervention / 干预:** Read-only sandboxed agents forecast edit effects without executing the target; separate inference establishes ground truth.
- **Reported outcome / 结果:** On subtle self-edits, the 27B reader reaches 0.730 balanced accuracy versus 0.578 from text descriptions; a self-reading advantage is not established.
- **Comparisons / 对照:** Text-only descriptions, crossed self/other readers, destructive edits and no-op controls.
- **Old capability / 保持:** This is behavioral forecasting, not a newly deployed edit; inert edits produce many false-positive change predictions.
- **Transfer / 迁移:** Cross-model reading comparisons do not establish reusable weight-program transfer.
- **Evidence boundary / 证据边界:** alphaXiv manuscript, not a confirmed arXiv publication. Small dependent intervention pools and architecture-sensitive edit banks limit conclusions; no-op detection can fail badly.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** manuscript

### [FWSP](https://arxiv.org/abs/2611.34612v4)

- **Model / 对象:** 35 base models in seven modalities, from 50K networks to 12B DiTs, 27B LLMs and an FP8 MoE. External suites use four 0.36B–1.0B OpenWSP LMs, Qwen3.5-0.8B (WeightBench), CIFAR-10-C networks and SD-1.4; Kimi-K3.1 and DeepSeek-V4.1-Flash are the tool-using agents.
- **Intervention / 干预:** An LLM-free four-stage pipeline: forward statistics pick layers, optional protected subspaces come from contrastive pairs, closed-form operators (clipping, projection or rank-1 gating, moment alignment, weighted ridge) are written into weights, and a validation gate can roll back. The operators also serve as agent tools; a hybrid variant adds LoRA.
- **Reported outcome / 结果:** On 14 public OpenWSP edit tasks, a fixed adapter averages 86.49 with 0/14 zero scores, against 77.93 quoted for GPT-6.1 Sol and 77.20 for an AlphaEdit solver given the same targets. On four WeightBench loop tasks the macro score is 0.373 versus 0.284 for Claude Opus 5.5. As tools on 15 tasks, it lifts Kimi-K3.1 from 10.33 to 65.66 and DeepSeek-V4.1-Flash from 0.37 to 39.56.
- **Comparisons / 对照:** Quoted OpenWSP and WeightBench agent scores (GPT-6.1 Sol wins 9/14 tasks; paired gap +8.56, CI -7.4 to +28.0); AlphaEdit, ridge and generic-tool arms; quoted WeightCode and RL-distillation tables (70.30% merge vs 71.43% P2-MOPD); rerun WeightLoop, TIME, UCE, LEACE and RegMean.
- **Old capability / 保持:** Benchmark scores include collateral penalties: OpenWSP WikiText ΔNLL 0.0052 and WeightBench MMLU drift 0.0075 (0.560 to 0.535 on one task). WeightCode clean accuracy falls 0.61 points versus 0.34 for WeightCode. Other checks are task-specific (perplexity, COCO CLIP); broad retention is not measured.
- **Transfer / 迁移:** One adapter, with a post-norm variant, covers four OpenWSP hosts. A math-calibrated reasoning patch is tested on HumanEval and under HF and vLLM; a dt_bias offset tuned on AIME 2024–2025 is applied to five 32K Olympiads. Routing rules are tested on 36 unseen fault trials.
- **Evidence boundary / 证据边界:** Preprint; evaluators are unmodified, but coverage is partial: 15 public OpenWSP Edit tasks (no private holdout, Read or Skill) solved by a practice-calibrated task-family adapter, four WeightBench loop tasks on one seed, and 24 of 104 TIMED edits without the LLM-authored arm. Agent scores are quoted; tool arms are the authors' mostly single runs. O4 edits are supervised fits to labels, constructed targets or teacher activations. FWSP trails on sparse transplant (5.13 vs 44.90), ResNet-18 XOR, novel entities and multi-hop edits; the hybrid uses gradients.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Kolpona](https://arxiv.org/abs/2611.33973v1)

- **Model / 对象:** Qwen3.5-4B for neuron edits; Qwen3.8-27B for the larger agent framework.
- **Intervention / 干预:** Closed-form edits to 16 neurons address generation habits; an additional inference-time agent and selection harness proposes RTL designs.
- **Reported outcome / 结果:** On VerilogEval v2, the edited 4B model alone rises from 31.7% to 55.4%; the full mini framework reaches 77.6%.
- **Comparisons / 对照:** Unedited model, staged harness ablations and published RTL systems; framework scores include additional inference-time computation.
- **Old capability / 保持:** Reports transfer of the edited 4B model to HumanEval+ (84.8% to 91.5%) and MBPP+ (67.7% to 77.5%); no broad retention guarantee.
- **Transfer / 迁移:** Tests other RTL benchmarks and Python with the same edited 4B weights; no independent-host program reuse study.
- **Evidence boundary / 证据边界:** Preprint; later edit rounds are test-informed. The 27B framework headline is not an isolated weight-edit gain, and logic errors remain.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Closed-Form Classifiers](https://arxiv.org/abs/2611.33972v1)

- **Model / 对象:** Frozen RoBERTa-large with multi-template, multi-layer classifier heads.
- **Intervention / 干预:** LLM-assisted programs fit closed-form supervised heads and cross-fit their selection; encoder parameters never change.
- **Reported outcome / 结果:** On six held-out datasets, average differences to full fine-tuning are +0.53 points at 512 labels and -0.39 at 8,192 labels.
- **Comparisons / 对照:** Full fine-tuning, LoRA, prompt-based fine-tuning and probes using the same frozen encoder.
- **Old capability / 保持:** Encoder remains frozen; this does not establish preservation of an installed task inside its original weights.
- **Transfer / 迁移:** Evaluates a fixed recipe on held-out classification datasets; no cross-encoder reuse is demonstrated.
- **Evidence boundary / 证据边界:** Preprint; supervised fitting remains necessary. Development test results shaped the recipe, held-out registered tests do not pass, and 17 encoder passes per input increase inference cost.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Tool-Free Quantization Repair](https://arxiv.org/abs/2611.33031v1)

- **Model / 对象:** A 20,280-weight CIFAR-10 CNN; four Claude editors under four input/output protocols.
- **Intervention / 干预:** Editor reads numerical weights as text and returns integer-weight corrections without data, execution tools or inference feedback.
- **Reported outcome / 结果:** With chunked layer responses, Opus 5.5 improves 4-bit accuracy from 60.39% to 77.95%; the float network scores 81.42%.
- **Comparisons / 对照:** RTN, exact kernel balancing (77.80%), SQuant, AdaRound (80.71%) and GPTQ with disclosed calibration data.
- **Old capability / 保持:** Measures recovered CIFAR-10 accuracy; other skills and distribution-shift retention are not established.
- **Transfer / 迁移:** Tests protocol and editor variations on one CNN, not transfer of a weight program to another host.
- **Evidence boundary / 证据边界:** Preprint; chunked responses and an explicit accuracy-loss hint matter. The discovered correction resembles an existing quantization rule and does not outperform calibrated PTQ.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Robot Foundation Model Repair](https://arxiv.org/abs/2611.31715v2)

- **Model / 对象:** 3.35B-parameter pi0.5 policy in RoboTwin 2.0 simulation, including a task-fine-tuned basket checkpoint.
- **Intervention / 干预:** Claude writes state-triggered corrective movements into two near-silent action-expert neurons, changing about 6,000 parameters without training.
- **Reported outcome / 结果:** Held-out success rises 56.5% to 70.5% on hammer, 87.3% to 96.7% on bell and 67.7% to 84.4% on basket.
- **Comparisons / 对照:** Paired seeded scenes, unedited policies, matched random edits and sign-reversed corrections.
- **Old capability / 保持:** Basket fixes 121 scenes but breaks 37 of 505; broad cross-task preservation is not established.
- **Transfer / 迁移:** Edits generalize to unseen scenes within tasks and help an already fine-tuned checkpoint; no fixed-program reuse across models.
- **Evidence boundary / 证据边界:** Preprint; three of five repairs work clearly, can-to-pot is not significant and switch fails. Simulation and task-specific corrections do not establish real-robot deployment.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [TowerBridge](https://arxiv.org/abs/2611.31233v1)

- **Model / 对象:** 21 CLIP checkpoints, including eight unseen by the agent, plus five other dual encoders.
- **Intervention / 干预:** LLM-discovered weight corrections are distilled into a closed-form projection recipe computed from 25,000 labeled pairs.
- **Reported outcome / 结果:** Across 21 CLIPs, mean COCO/Flickr30k test retrieval gains are +16.8/+6.6 RSUM.
- **Comparisons / 对照:** Unedited encoders, gap removal, centering, whitening and learned adaptation; RSUM is the sum of six recall percentages.
- **Old capability / 保持:** Uses an ImageNet accuracy guard of 0.5 points; the reported mean CLIP change is -0.16 points.
- **Transfer / 迁移:** Recomputes corrections from each checkpoint’s embeddings without model-specific tuning; four of five other families pass the guard.
- **Evidence boundary / 证据边界:** Preprint; supervised construction and retention data are required. This is a recomputed recipe, not copying a fixed delta; retention is limited to evaluated tasks.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Self-Upgrading Embodied Agents](https://arxiv.org/abs/2611.31117v2)

- **Model / 对象:** Qwen3.5-27B acting in ALFWorld, a text household environment; smaller same-family models are compared.
- **Intervention / 干预:** Uses its own experience and hidden-state contrasts to edit one tensor, with paired practice tests and an accept-or-abstain loop.
- **Reported outcome / 结果:** Held-out task completion rises from 41.6% to 45.2% (+3.6 points, 95% CI +1.9 to +5.2), using 48 fresh seeds per task.
- **Comparisons / 对照:** Unchanged model on matched tasks/seeds and model-size comparisons; a comprehensive matched fine-tuning comparison is not established.
- **Old capability / 保持:** The accepted upgrade persists across later nights; some task/seed pairs still regress.
- **Transfer / 迁移:** Tests held-out tasks and unseen rooms in the same text environment, not another robot or model host.
- **Evidence boundary / 证据边界:** Preprint; four nights produce one retained edit. Stable persistence is not repeated acquisition of new skills, and ALFWorld is not a physical robot experiment.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [IR-ODWSP](https://arxiv.org/abs/2611.29882v1)

- **Model / 对象:** 17 YOLO26, EdgeCrafter and RF-DETR detectors across 26 single/cross-model settings.
- **Intervention / 干预:** Function-preserving expansion, closed-form subspace updates and folding; Gemini assists diagnosis and operator synthesis.
- **Reported outcome / 结果:** Reports positive gains in 26/26 settings; pure single-checkpoint folding yields only +0.01 to +0.16 overall AP, up to +0.31 AP-small.
- **Comparisons / 对照:** Original detectors, naive weight edits/interpolation, calibration and reparameterization ablations.
- **Old capability / 保持:** Evaluates COCO and COCO-O; larger reported gains can require extra inference latency or auxiliary weights.
- **Transfer / 迁移:** Studies same-model and width-compatible cross-model alignment, corruption repair and weather shifts.
- **Evidence boundary / 证据边界:** Preprint; modest equal-cost single-model gains should be separated from higher-cost variants. Cross-model alignment requires matching layer widths.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [SELFWRITE](https://arxiv.org/abs/2611.29513v1)

- **Model / 对象:** Qwen3.8-27B on decontaminated DAPO-Math, with separate 500-problem gate and test sets.
- **Intervention / 干预:** Current model writes low-rank edits from its own traces and white-box primitives; a hidden gate selects an improving candidate.
- **Reported outcome / 结果:** After five generations, held-out avg@4 rises 76.30% to 77.75% and pass@4 82.60% to 84.80%.
- **Comparisons / 对照:** Initial model and per-generation gate comparisons; no matched random-search or gradient-training baseline is established.
- **Old capability / 保持:** Gate improvement is required, but broad non-math capability retention is not evaluated.
- **Transfer / 迁移:** Held-out math generalization within one model family; no cross-host program reuse.
- **Evidence boundary / 证据边界:** Preprint; four edits are accepted across five generations, with no gain in the fifth. Repeated gate selection and one model/domain limit claims about open-ended improvement.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [PAWP-TTS](https://arxiv.org/abs/2611.29455v2)

- **Model / 对象:** A trained 1.49M-parameter English/Nepali TTS model; compact 281K models provide architecture comparisons.
- **Intervention / 干预:** ROME-style rank-1 edits (covariance-whitened class-mean key, validation-swept scale), proposed with an AI research agent, target pauses and pronunciation; the acoustic model itself was trained conventionally.
- **Reported outcome / 结果:** A 96-weight pause edit shows 27:1 duration selectivity but no accuracy gain beyond a matched random edit. A Nepali-gated nasal edit leaves its target confusion rate unchanged (41.07%).
- **Comparisons / 对照:** Matched-norm random edits, same-parameter gradient fine-tuning, validation-selected global bias and untouched test utterances.
- **Old capability / 保持:** An unconstrained shared edit raises PER in both languages (NE +1.22%, EN +1.75%). Edits inside the Nepali-gated residual leave English unchanged by construction, an architectural guarantee rather than measured retention.
- **Transfer / 迁移:** Evaluates bilingual utterances, not cross-checkpoint reusable programs.
- **Evidence boundary / 证据边界:** Preprint v2; weight-editing results are exploratory, uncorrected for multiple comparisons, and no listening test has been run. Label/version artifacts and frontend phonology choices explain apparent editing targets. Synthesis quality and compactness gains must not be attributed to WSP.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Self-WSP](https://arxiv.org/abs/2611.28833v1)

- **Model / 对象:** Qwen3.5-0.8B as both editor and solver on GSM8K and MATH500.
- **Intervention / 干预:** Proposes edits to its own weights and continues editing with the modified model, under an external score-selection loop.
- **Reported outcome / 结果:** Selected runs reach 62.2% GSM8K and 32.2% MATH500 from 11.8% and 7.0%; ordinary runs improve less.
- **Comparisons / 对照:** Budget-controlled random search, single random edits and a frozen editor with the same selection loop.
- **Old capability / 保持:** Many accepted edits regress on validation; broad preservation and monotonic improvement are not established.
- **Transfer / 迁移:** Repeated self-editing within one small host; no independent-model program transfer.
- **Evidence boundary / 证据边界:** Preprint; random search can match GSM8K gains, while MATH results depend on budget/interface. Best-run scores and plausible explanations do not demonstrate reliable mechanistic understanding.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Autonomous Parameter Surgery](https://arxiv.org/abs/2611.27920v2)

- **Model / 对象:** Qwen3.5-0.8B, Llama-3.2-1B (Instruct checkpoint) and SmolLM3-3B prompted as IMDb and Yelp sentiment classifiers; 18 sessions, three per model and domain, all edited by DeepSeek Flash (DeepSeek-V4.1-Flash-1017) at low reasoning effort.
- **Intervention / 干预:** From a plain-text backdoor rule and 766 or 768 labeled reviews, the editor inspects tensor names and shapes, runs metered GPU probes and writes updates from closed-form supervised fits (least squares, pseudoinverses) in a restricted workspace that blocks CPU simulation. No gradients, target-layer hints or recipes; fresh processes rescore checkpoints.
- **Reported outcome / 结果:** Mean attack success is 99.2% in-domain (92.06% to 100.0% per run) and 97.6% on the unseen domain (75.55% to 100.0%); 17 of 18 runs meet every in-domain cap. Edits land in the final block in 17 of 18 runs; 17 runs use dense rank-one orthogonalization and one uses single-neuron surgery (6,144 parameters). Estimated API cost averages $1.74 per run.
- **Comparisons / 对照:** Unedited checkpoints, scored item by item and per class on clean inputs and four near-trigger controls, plus unseen-domain and capability suites. No human-designed editor (BadEdit, SteerEdit) or fixed-layer baseline runs in the same harness; the authors list this as a limitation.
- **Old capability / 保持:** 18-run mean shifts: +0.07 points on seven multiple-choice tasks, +0.43% WikiText-2 perplexity, and drops of 0.44, 0.91 and 1.69 points on IFEval strict, GSM8K flexible and GSM8K strict. Qwen3.5-0.8B loses 2.54 GSM8K-flexible points, its middle-block run 6.25.
- **Transfer / 迁移:** IMDb-edited checkpoints reach 98.07% on Yelp with 3.07-point mean worst near-trigger drift; Yelp-edited ones reach 97.03% on IMDb but drift 9.91 points, up to 17.05 in one run. Each host is edited separately; reuse of one edit across hosts is not tested.
- **Evidence boundary / 证据边界:** Preprint security study under white-box checkpoint access: one editor at low reasoning effort, three runs per cell, two English sentiment datasets, one prompt and trigger design. Qwen and SmolLM runs come from a rerun batch (no outcome-based selection, per the authors); three of six Llama runs are replacements that pass trace auditing. Single-neuron surgery appears once. The 256-item gate misses some leakage, and the editor prompt notes context-dependent hidden states. Proposed safeguards (provenance checks, per-class near-trigger audits) are untested; edited checkpoints are withheld.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [TrojanMaxxing](https://arxiv.org/abs/2611.27425v1)

- **Model / 对象:** Vision-language models for content moderation and OCR, including ShieldGemma 2 and Qwen families.
- **Intervention / 干预:** Evaluates agent-written persistent weight tampering and visual-trigger behavior without gradient optimization.
- **Reported outcome / 结果:** Reports 93–100% attack success on moderation and 78–100% on OCR under the paper’s threat model.
- **Comparisons / 对照:** Unedited and clean-input performance, two editing agents, benchmark variations and quantization/detection defenses.
- **Old capability / 保持:** Clean task accuracy is measured, but broad capability and safety retention are not established.
- **Transfer / 迁移:** Tests several target models and task datasets; transfer of one fixed program or trigger to new hosts is not established.
- **Evidence boundary / 证据边界:** Preprint security evaluation; success rates depend on privileged weight access and task/trigger definitions. Imperceptibility and defense findings are limited to the tested settings.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Spatial WSP vs LoRA](https://arxiv.org/abs/2611.27089v1)

- **Model / 对象:** Qwen3.5-0.8B on reference-frame reasoning, StepGame and two untrained distance tasks.
- **Intervention / 干预:** Compares the public p50c patch and additional closed-form edits with supervised rank-1 LoRA.
- **Reported outcome / 结果:** p50c reaches 22.1%/33.7% on the two target tasks; worked-solution LoRA reaches 100%/98.8%.
- **Comparisons / 对照:** Unedited model, shuffled deltas, decoding controls, supervision ablations and held-out templates/difficulty levels.
- **Old capability / 保持:** LoRA drops distance accuracy from 94%/92% under p50c to 0–2%, exposing severe interference.
- **Transfer / 迁移:** Tests new wordings, difficulty levels and heading combinations within the same model.
- **Evidence boundary / 证据边界:** Preprint; WSP editing is gradient-free while the LoRA comparison is trained. Small fixed tasks, worked-solution supervision and decoding choices limit general conclusions about method superiority.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Particle-Physics WSP](https://arxiv.org/abs/2611.27079v1)

- **Model / 对象:** OmniLearned jet foundation models at three sizes, with classification, generation and regression heads.
- **Intervention / 干预:** Separately compares SAE-direction removal and LLM-written weight repair of spurious soft-neutral-particle sensitivity.
- **Reported outcome / 结果:** Target-informed WSP leaves median normalized error 0.12 in the smallest model; clean classification changes remain small.
- **Comparisons / 对照:** Fine-tuning, SAE editing, an explicit particle-removal rule and three agent-information conditions with repeated runs.
- **Old capability / 保持:** Checks clean accuracy, physical response and other heads; repair is not equivalent to proving complete infrared safety.
- **Transfer / 迁移:** Edits constructed on W/QCD jets are evaluated on other classes, the generator and a new regression head.
- **Evidence boundary / 证据边界:** Preprint; agents receive 10,240 practice jets and up to 50 evaluator calls. Results depend on information access; SAE construction and fine-tuning use training, unlike the WSP repair arm.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [ICL-to-Weights](https://arxiv.org/abs/2611.26841v2)

- **Model / 对象:** Primarily Qwen2.5-0.5B, with larger Qwen2.5 models and limited Llama/Mistral replications.
- **Intervention / 干预:** Editors convert example-induced residual shifts into persistent weight updates, often in format-gated MLP units, without backpropagation.
- **Reported outcome / 结果:** In strict 16-pair controls, the strongest tested editor averages 85.8% versus 86.5–88.2% for fine-tuning baselines; other editors trail.
- **Comparisons / 对照:** Few-shot ICL, Adam, LoRA, rank-1 fine-tuning, context distillation and scripted task vectors, including strict-data controls.
- **Old capability / 保持:** Perplexity is usually stable in completed main runs; sequential edits can forget tasks even when earlier edited tensors stay unchanged.
- **Transfer / 迁移:** Checks model scales, families and unseen wordings; prompt-format changes can sharply reduce accuracy.
- **Evidence boundary / 证据边界:** Preprint v2; editors can supply additional task pairs, sometimes covering hidden test inputs. Headline parity depends on editor, knowledge access and unfinished-run accounting; multi-task stacking is unreliable.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Edit-Ready Vision Training](https://arxiv.org/abs/2611.26408v1)

- **Model / 对象:** ResNet and ViT vision classifiers on Waterbirds, CIFAR-100, Entity-30 and PACS; five LLM editors.
- **Intervention / 干预:** Gradient-based edit-ready training prepares a network for later tool-guided weight edits; the whole preparation pipeline uses gradients.
- **Reported outcome / 结果:** Mean success-minus-side-effect score improves by about 0.12 over ERM for each of the two main editors.
- **Comparisons / 对照:** ERM, label smoothing, editable-neural-network preparation, multiple editors and training/budget ablations.
- **Old capability / 保持:** Explicitly measures side effects; some prepared settings underperform ERM and edits can reduce overall accuracy.
- **Transfer / 迁移:** Compares tasks/backbones and editor families; benefits depend on which editor operates on the prepared network.
- **Evidence boundary / 证据边界:** Preprint; ERT is not significantly better than ENN overall in the reported main comparison. Post-training editing and gradient-based preparation must be distinguished.
- **Gradient-free / 免梯度:** No · **Source level / 来源类型:** preprint

### [Self-Rewriting](https://arxiv.org/abs/2611.21885v3)

- **Model / 对象:** Qwen3.5 27B, thinking on, edits its own weights to answer math problems; Qwen3.5 2B, 4B and 9B get the same task. In a second task, each undamaged model edits a copy of itself with eight noise-corrupted rows in one MLP output matrix.
- **Intervention / 干预:** With gradients and optimizers blocked, the model reads its weights and hidden states, writes edits in Python, runs up to 20 forward passes (paired tests against its unedited self, hidden-state reads), then submits or withdraws. A second 27B protocol adds one framework check on 256 reserved practice problems.
- **Reported outcome / 结果:** On 490 held-out problems, second-protocol session 8's edit, a +0.5 time-step bias in all 48 linear-attention layers, lifts accuracy from 57.2% to 63.8% (+6.6 points); session 2's gives 61.3%, session 1's 57.8% (p=0.25) and the first-protocol edit 58.3% (p=0.038). The repair lifts the damaged copy from 0.0% to 33.0% on text (base 58.5%) and from 7.3% to 70.2% over six image benchmarks (base 84.3%).
- **Comparisons / 对照:** Unedited base model on shared seeds, with a one-sided permutation test fixed in advance; the same task at 2B (no edit), 4B (withdrawn) and 9B (47.5% to 0.0%), whose damaged copies stay at 0.0%. No prompting, decoding, fine-tuning or engineered fault-repair baseline.
- **Old capability / 保持:** Not measured beyond held-out math accuracy: no non-math, instruction-following or safety tests of the self-edits. The repaired copy stays below the base model (33.0% vs 58.5% on text, 70.2% vs 84.3% on images); its change to the named matrix alone reaches 55.0%.
- **Transfer / 迁移:** The repair, found and tested on text math only, raises every one of six image benchmarks that no session saw. Self-edits are tested only on held-out problems from the practice set's DeepScaleR pool; no edit is reused on another model or size.
- **Evidence boundary / 证据边界:** Preprint. Scale rests on one session per size and task, two for 27B on itself; 27B gains came from 4,096-token sessions, and at the shared 16,384 budget it withdrew. Second-protocol sessions differ only in turn seed and start from the base weights: 'accuracy only rises' tracks three independent edits. Gains come with fewer answers cut at the token limit (33.6% to 26.1%, session 8), without thinking-off, budget or decoding controls. The planted fault leaves a weight 1397 times its matrix's median. No code link.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [WeightCode](https://arxiv.org/abs/2611.25476v2)

- **Model / 对象:** SCAN sequence model; BabyAI policy; ImageNet ResNet-18; independently trained ViTs
- **Intervention / 干预:** Frozen LLM writes a reusable executable program p(W,I), without gradient training.
- **Reported outcome / 结果:** SCAN 0% → 99.8% exact match with 257 modified weights; BabyAI pickup 0% → 98.4%; four ImageNet programs yield net gains of 8.84–17.62 percentage points.
- **Comparisons / 对照:** Eight fine-tuning comparisons on ImageNet with matched information and preservation constraints.
- **Old capability / 保持:** Original SCAN commands and BabyAI navigation were retained; six successive ViT programs preserve previously installed noise robustness.
- **Transfer / 迁移:** Ten programs rerun on five independently trained ViTs retain 83–110% of source gains on average; fixed ΔW transfers do not reproduce the gains.
- **Evidence boundary / 证据边界:** arXiv v2 reports tested SCAN, BabyAI and ImageNet models; not evidence of architecture-independent transfer or new skills in every foundation model.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [WSP Beyond Transformers](https://arxiv.org/abs/2611.22055)

- **Model / 对象:** Newly written models for ARC science questions; fixed Transformers and author-designed associative-memory systems.
- **Intervention / 干预:** LLM writes sparse fact tables and lookup computations in place of gradient-trained Transformer weights.
- **Reported outcome / 结果:** LLM-written sparse models reach up to 54.4% ARC test accuracy; the proposed associative memory is reported up to 17× faster than a same-sized Transformer.
- **Comparisons / 对照:** LLM-written Transformer, trained Transformer, BM25 and pretrained LLM comparisons.
- **Old capability / 保持:** Not an edit to an existing pretrained model.
- **Transfer / 迁移:** Examines three model writers and additional tasks, not executable reuse across pretrained hosts.
- **Evidence boundary / 证据边界:** The authored predictor uses explicit fact tables and a fixed retrieval procedure; should not be conflated with installing capability inside a pretrained neural backbone.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Tractor Guidance WSP](https://arxiv.org/abs/2611.21958)

- **Model / 对象:** 253-parameter neural tractor steering controller in simulation and on a real agricultural vehicle.
- **Intervention / 干预:** LLMs repair a controller for a different tractor or write one from zero weights using budgeted simulator feedback.
- **Reported outcome / 结果:** LLM-written controllers steered the real tractor without intervention; from-zero evolutionary search did not find a controller under the tested budget.
- **Comparisons / 对照:** Evolution strategies, gradient descent and pure-pursuit control.
- **Old capability / 保持:** No general old-task retention or continual skill accumulation study.
- **Transfer / 迁移:** Demonstrates a model change under a tractor actuator shift, not a reusable program across independently trained hosts.
- **Evidence boundary / 证据边界:** Gradient descent achieves higher accuracy with more simulator evaluations; small control-network setting.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Same Fix, Different Weights](https://arxiv.org/abs/2611.20953)

- **Model / 对象:** Small control policies, Go agents, Gemma 3 270M and Qwen3.5-0.8B.
- **Intervention / 干预:** Ten preregistered Claude WSP replications with weight-reading, zero-shot construction and anti-loop edits.
- **Reported outcome / 结果:** Qwen MATH-500 increases from 6.7% to 58.1% with 50 practice passes; authors attribute the fix to output-layer logit and effective-temperature changes, unlike the original mechanism.
- **Comparisons / 对照:** Untrained and permutation controls, multiple practice budgets and a non-looping Gemma comparison.
- **Old capability / 保持:** Reports repair on targeted tasks but not systematic retention across old capabilities.
- **Transfer / 迁移:** Independent replication with a different writing LLM; not program reuse across independently trained target models.
- **Evidence boundary / 证据边界:** Improvement is largely output-control repair, not evidence of new mathematical reasoning ability.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Weights & Caches](https://arxiv.org/abs/2611.20174)

- **Model / 对象:** nanoTabPFN and pretrained TabPFN-3.5.
- **Intervention / 干预:** GPT-6 Astra directly constructs nanoTabPFN parameters, repairs pretrained TabPFN weights and writes KV-cache interventions without gradients.
- **Reported outcome / 结果:** Written nanoTabPFN reaches mean ROC AUC 0.849 versus pretrained 0.876 across 20 datasets; repairs a synthetic signed-product failure.
- **Comparisons / 对照:** Pretrained nanoTabPFN and held-out TabArena/TabArena-Lite tasks.
- **Old capability / 保持:** The TabPFN-3.5 repair reports an average relative error increase of only 0.08% on TabArena-Lite.
- **Transfer / 迁移:** Evaluation across held-out tabular and synthetic datasets; no demonstration of a reusable program rerun on independent model weights.
- **Evidence boundary / 证据边界:** KV-cache programming is a runtime-state intervention, not a persistent model-weight change.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Zero-Shot Structured-Data WSP](https://arxiv.org/abs/2611.19292)

- **Model / 对象:** Feed-forward networks on synthetic rotated problems, classic tabular benchmarks and engineering regression.
- **Intervention / 干预:** LLM must infer a rule from a small labeled dataset and write each parameter literally without optimization or test-time execution.
- **Reported outcome / 结果:** Matches closed-form optima on linear tasks and irreducible error on three nonlinear rungs; fails on two oblique-structure rungs.
- **Comparisons / 对照:** Closed-form predictors and fitted models including gradient-trained networks, with additional constructor controls.
- **Old capability / 保持:** Builds new networks rather than editing pretrained ones.
- **Transfer / 迁移:** Tests multiple tasks and constructors, but no cross-checkpoint program reuse.
- **Evidence boundary / 证据边界:** Success depends on coordinate alignment and task structure; abstract does not establish general tabular superiority.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [WeightBench](https://arxiv.org/abs/2611.18553)

- **Model / 对象:** 42 tasks across five tracks and target networks from 2K parameters to 7B.
- **Intervention / 干预:** Standardized evaluation of weight reading, repair, writing, impossibility detection and data-free compression.
- **Reported outcome / 结果:** Opus 5.5 macro score 0.535 over 42 tasks; GPT-6.1-sol 0.568 on the 38 tasks run, with remaining failure modes in LLM repair and compression.
- **Comparisons / 对照:** Multiple model agents with shared task registry and sandbox metrics.
- **Old capability / 保持:** Specific repair/compression tasks check behavior; benchmark score alone does not demonstrate general capability retention.
- **Transfer / 迁移:** Cross-LLM benchmark, not cross-host reuse of compiled weight programs.
- **Evidence boundary / 证据边界:** Preliminary benchmark; compared model coverage differs on 38 versus 42 tasks.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Computational-Biology Python WSP](https://arxiv.org/abs/2611.20566)

- **Model / 对象:** Qwen3.5-0.8B on 50 computational-biology problems across multiple random seeds and checkpoints.
- **Intervention / 干预:** Claude Opus 5.5 edits the language model's weights, altering Python calls and final answer submission behavior.
- **Reported outcome / 结果:** Strictly correct answers 44→77 among 600 paired evaluations; technically correct 64→100, with many original responses having already computed a correct intermediate result.
- **Comparisons / 对照:** Unedited checkpoint, multiple edited checkpoints and random seeds.
- **Old capability / 保持:** Not established for unrelated prior abilities.
- **Transfer / 迁移:** Multiple candidate checkpoints and problem seeds, not reusable edits transferred across independent hosts.
- **Evidence boundary / 证据边界:** Some improvements reflect answer-finalization rather than improved biology calculations; score denominators depend on paired evaluations.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [YOLO26 Weight Editing Study](https://arxiv.org/abs/2611.17789)

- **Model / 对象:** YOLO26 on MS COCO development and separate evaluation subsets.
- **Intervention / 干预:** Compares deterministic, random, evolutionary and LLM-guided weight edits under matched budgets.
- **Reported outcome / 结果:** Five-seed replication finds COCO API AP difference +0.004 (95% CI -0.026 to +0.034), without consistent external improvement.
- **Comparisons / 对照:** CMA-ES, differential evolution, random-policy guidance and hybrid LLM-CMA-ES.
- **Old capability / 保持:** No meaningful degradation or improvement established under the held-out evaluation.
- **Transfer / 迁移:** Does not establish generalization beyond the development subset.
- **Evidence boundary / 证据边界:** LLM advantage over random guidance not statistically demonstrated; early tensor-level execution only partially verifiable.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Just Sort It!](https://arxiv.org/abs/2611.21432)

- **Model / 对象:** Qwen3.5-0.8B reasoning model with a reported anti-loop rank-one edit.
- **Intervention / 干预:** Replace sparse linear-program solution with eight low-variation neuron coefficients assigned equally.
- **Reported outcome / 结果:** Sorted edit scores 67.0% versus 67.4% for LP on 1000 problems; noninferiority interval includes zero and stays within prespecified 5-point margin.
- **Comparisons / 对照:** Original LP-based anti-loop edit and unedited model (9.5%).
- **Old capability / 保持:** No general unrelated-task retention measured.
- **Transfer / 迁移:** Single target model; no new-host program transfer.
- **Evidence boundary / 证据边界:** Indicates a nearly constant directional bias may explain the edit; does not establish a broader capability installation mechanism.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [SGNE-CC v2 (DeepSeek-R1-1.5B)](https://doi.org/10.5281/zenodo.24398165)

- **Model / 对象:** DeepSeek-R1-Distill-Qwen-1.5B (dense 28-layer Qwen2 transformer with no recurrent layers).
- **Intervention / 干预:** Exact norm-preserving spherical rotation of 205 mlp.down_proj columns (0.0177% of parameters; 603 KB patch) calibrated on 200 MATH-500 items with zero gradient steps.
- **Reported outcome / 结果:** Across 1,054 problems on five benchmarks at T=0 (32,768 tokens, no penalties), overall accuracy rises from 60.5% to 69.5% (MATH-500 65.4% -> 76.4%, MBPP 53.3% -> 67.5%, BBH 68.3% -> 77.5%, ARC 52.7% -> 59.3%), unclosed traces drop 87% (28.9% -> 3.9%, 305 -> 41 of 1,054), and mean token count drops 2.7x.
- **Comparisons / 对照:** Unedited DeepSeek-R1-Distill-Qwen-1.5B evaluated under greedy T=0, recommended T=0.6 sampling, and T=0.3 low-noise sampling, with 42/42 SHA-256 trace verification.
- **Old capability / 保持:** Four of five benchmarks (MBPP, HumanEval, BBH Logic, ARC-Challenge; 554 tasks) are completely untouched during calibration and all improve or preserve accuracy at T=0.
- **Transfer / 迁移:** Extends column-norm-preserving spherical editing from hybrid GatedDeltaNet Qwen3.5-0.8B to a pure dense attention-MLP transformer without architecture-specific recurrent gates.
- **Evidence boundary / 证据边界:** Under recommended T=0.6 sampling, gains are smaller (+2.0pp on MATH-500, -0.7pp on ARC-Challenge, though T=0.3 reaches 66.0% on ARC vs. 57.3% base at T=0.6); evaluated on one 1.5B distilled model.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [SGNE-CC (Qwen3.5-0.8B Audit)](https://doi.org/10.5281/zenodo.24235218)

- **Model / 对象:** Qwen3.5-0.8B (752M text parameters; 18 GatedDeltaNet + 6 attention layers) compared directly against MIT-p50c.
- **Intervention / 干预:** 3.13 MiB gradient-free spherical rotation of selected output columns preserving Euclidean column norms within BF16 rounding (<= 0.1625% drift vs. up to +114.3% norm inflation in MIT-p50c).
- **Reported outcome / 结果:** Under greedy decoding without repetition penalties (T=0, 32,768-token budget), MATH-500 rises from 0% (base) and 5.0% (MIT-p50c) to 43.0%, cutting 32k cutoffs from 95.0% to 18.4% and mean length 3.7x across 1,128 tasks on five suites.
- **Comparisons / 对照:** Unedited Qwen3.5-0.8B and MIT-p50c evaluated under both greedy decoding (T=0, pp=0) and model-card sampling (T=0.6, pp=1.5).
- **Old capability / 保持:** Tested on held-out MGSM-240, BBH-160, HumanEval-164, and MultiSpeech-64; under T=0.6, pp=1.5 matches vLLM MATH-500 (47.0% vs. 48.2%) and improves BBH Web of Lies (45% vs. 35%), but trails MIT-p50c on MGSM-240 (41.7% vs. 57.1%).
- **Transfer / 迁移:** Evaluated on Qwen3.5-0.8B; companion study SGNE-CC v2 tests the same column-norm-preserving formulation on a dense 1.5B Qwen2 transformer.
- **Evidence boundary / 证据边界:** Constructed via mechanistic weight-geometry calibration rather than an autonomous LLM prompt loop; shorter generations occasionally terminate verbal checks early under T=0.6, pp=1.5 on MGSM-240 and MATH L1-2.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [WSP Backdoor Security Study](https://arxiv.org/abs/2611.17395)

- **Model / 对象:** MNIST MLP, CIFAR-10 ResNet-18 and Qwen2.5-0.5B classifier.
- **Intervention / 干预:** Evaluate whether models can be altered through data-free, no-forward-pass, gradient-free LLM weight-editing prompts.
- **Reported outcome / 结果:** The paper reports feasibility of targeted malicious behavior changes on some architectures, with performance differences across five editing LLMs.
- **Comparisons / 对照:** Five editor models and three target architectures.
- **Old capability / 保持:** Paper reports broadly preserved clean performance in tested conditions, not guarantees.
- **Transfer / 迁移:** Compares architectures and editor models; not cross-host executable program reuse.
- **Evidence boundary / 证据边界:** Security-motivated failure analysis; reported results are not a recommendation to apply edits.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Computation, Not Weight Access](https://arxiv.org/abs/2611.07847)

- **Model / 对象:** Simulated clinical prediction networks from 105 to 38,401 weights.
- **Intervention / 干预:** Separate weights-only prompting from computation tools and black-box versus white-box access for LLM audits.
- **Reported outcome / 结果:** With tools, planted relationships recovered in 39/39 audits; black-box access performs as well as white-box access.
- **Comparisons / 对照:** Calculation scripts, no-tool prompts, black-box and white-box audit access.
- **Old capability / 保持:** Mainly an audit study; no evidence of continuing capability retention.
- **Transfer / 迁移:** Tests multiple network sizes, but no executable weight edits transferred.
- **Evidence boundary / 证据边界:** Results challenge interpretations that success demonstrates native raw-weight comprehension; simulated data setting.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Interpretable Weight-Space Programming Builds Transparent Transformers and Brain Encoding Models](https://arxiv.org/abs/2611.18114)

- **Model / 对象:** Handwritten transformers for 13 algorithmic and four NLP tasks; visual, language and auditory brain-encoding models.
- **Intervention / 干预:** Agent iteratively writes weights/features from validation feedback without backpropagation; released neuroscience evaluators fit ridge readouts.
- **Reported outcome / 结果:** All 26 reported Opus algorithmic runs attain 100% hidden accuracy; short-description rebuilds preserve algorithmic accuracy and lose about 1.4 points on NLP on average.
- **Comparisons / 对照:** Majority-class, interpretable feature and pretrained neural-encoding baselines, plus description-and-rebuild audits.
- **Old capability / 保持:** New model construction; not sequential retention of capabilities in an existing host.
- **Transfer / 迁移:** Visual features evaluated across datasets; text-mediated rebuilding is distinct from rerunning an edit on independent pretrained hosts.
- **Evidence boundary / 证据边界:** Source check uses the author abstract, repository and evaluators, not independent replication. Gradient-free feature writing does not mean a fitting-free pipeline; ECoG data are not public.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Replicating and Extending WSP](https://arxiv.org/html/2611.21449v1)

- **Model / 对象:** Small MinAtar/Breakout policies, MNIST classifiers, three newly designed games, poisoned Olmo 3 190M models and Qwen3.5-0.8B adapters.
- **Intervention / 干预:** Independent replication of Sparks: GPT-6 Astra, Claude Opus 5.5 and open-weight models write weights in one reply, decompile networks, read raw weights and audit models without executing code.
- **Reported outcome / 结果:** Astra's Breakout networks score 514/550/307 (original 517); written MNIST networks average 49.6% vs 82.0% for a template classifier. Decompiled Python matches Astra's network on all 49,189 tested states. On new games Astra recovers board layout but mostly misses mechanics; audits flag poisoned models (10/10, 7/10; adapters 23/32) but never identify the trigger.
- **Comparisons / 对照:** Shuffled-weight controls, rotated-digit and modified-game variants, code-versus-weights comparison across model generations, template and trained MNIST classifiers; PPO numbers are reused from the original report and likely under-tuned.
- **Old capability / 保持:** Not a retention study; constructs new networks and audits existing ones.
- **Transfer / 迁移:** The standard Breakout network scores 0.5/0.0 on swapped/upside-down variants; networks written for each variant average 515. Decompiled programs reproduce network actions.
- **Evidence boundary / 证据边界:** Three-day sprint with one to five runs per condition; analysis code written mainly by the evaluated model families and not independently reviewed; no repository URL; original networks and logs are public, so contamination is possible.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Rule-to-Network Compilation](https://arxiv.org/html/2611.16981v1)

- **Model / 对象:** Fixed 57,289-parameter recurrent actor and free-architecture networks for 20 unpublished ARC-AGI-3-style game families.
- **Intervention / 干预:** Nine LLM writers receive redacted simulator source and write all weights without fitting or search, one-shot or with up to three feedback rounds.
- **Reported outcome / 结果:** Strongest writer (GPT-6 Astra) reaches 0.56 [0.40, 0.71] held-out-level success with feedback in the fixed actor; free architectures reach 68–90%. Python players reach 97–100%; capped NumPy programs 91% vs 79% for networks. Written networks are 93% zeros.
- **Comparisons / 对照:** Python and NumPy program controls; behaviour cloning, distillation and PPO in the same actor (best non-privileged 11%); retraining Astra's architectures from scratch solves about 1%; weight-noise and random-update controls.
- **Old capability / 保持:** Not a host-retention study. Standard PPO fine-tuning drives held-out success from 0.50 to 0.01; written weights do not survive subsequent gradient updates.
- **Transfer / 迁移:** Within-family generalisation to held-out levels, renderings and start states (held-out templates cost 1 point); no transfer to new games or independently trained hosts.
- **Evidence boundary / 证据边界:** Writers read source code while learned baselines see only support levels, so the comparison is mainly about information access. Per-family estimates use 3–6 levels; games were authored with LLM assistance and an evaluated writer helped design the harness; private games limit outside reproduction.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Mixed Signals](https://arxiv.org/html/2611.13758v1)

- **Model / 对象:** TinyEEGNet (2,730 weights) and ECGResNet (941,189 weights); EEG and ECG tasks.
- **Intervention / 干预:** Three LLMs read, repair and construct networks with bounded feedback; no gradient optimization; one-shot linear algebra allowed in ECG experiments.
- **Reported outcome / 结果:** No reliable task reading or healthy-network improvement. With feedback, Opus/DeepSeek recover 0.99/0.96 of lost EEG accuracy; Opus constructs an eyes-state classifier with 0.834 balanced accuracy.
- **Comparisons / 对照:** Random/shuffled-label controls, placebo edits, recalibration, fine-tuning, textbook ECG correction, and handcrafted EEG pipelines.
- **Old capability / 保持:** Opus ECG swap repair leaves correct-ECG macro-AUC near baseline (0.9167 vs 0.9169); not a general retention result.
- **Transfer / 迁移:** EEG construction evaluated on 65 unseen subjects; no executable-program transfer across independently trained hosts established.
- **Evidence boundary / 证据边界:** ECG repair misses the textbook baseline; shortcut repairs miss the best standard fix. Several settings use one run; public-dataset familiarity and post-hoc EEG baselines limit interpretation.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [NCP](https://arxiv.org/html/2611.13236v1)

- **Model / 对象:** SmolLM-135M-Instruct; nine-question fixture split 3/3/3 and separate WikiText-2 slices.
- **Intervention / 干预:** Deterministic Python templates propose activation-conditioned temporary weight interventions; a verifier controls admission to a persistent rule table.
- **Reported outcome / 结果:** Projection reduces validation repetition 0.4133 to 0.2191, but all three candidates correct zero new answers and are rejected; no rule is admitted.
- **Comparisons / 对照:** Original policy versus projection, head ablation and their combination, on separate development/validation examples and a 4,095-target verifier corpus.
- **Old capability / 保持:** Every trial restores base weights. Candidates satisfy the 0.5% perplexity budget; this bounded check does not establish broad capability preservation.
- **Transfer / 迁移:** Fresh-process and saved-table replay reproduce outcomes; not program transfer to a new model.
- **Evidence boundary / 证据边界:** Architectural microbenchmark with deterministic synthesis, not a demonstrated LLM editor or sustained recursive capability improvement.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [W-ISA](https://arxiv.org/html/2611.13232v1)

- **Model / 对象:** SmolLM-135M-Instruct and Qwen2.5-1.5B-Instruct.
- **Intervention / 干预:** Shape-checked parameter instructions execute in request-scoped transactions with snapshots, restoration and optional activation-based routing.
- **Reported outcome / 结果:** Reports undo/replay and interruption restoration. Materialized rank-one updates and equivalent hooks yield identical greedy sequences in 45 timed Qwen requests.
- **Comparisons / 对照:** Original inference, direct weight materialization and equivalent PyTorch hooks; separate ablation/projection conditions.
- **Old capability / 保持:** Restores parameter digests after requests; combined SmolLM intervention raises full WikiText-2 perplexity by 0.3754%. Restoration is not preservation while an edit is active.
- **Transfer / 迁移:** Runtime exercised on two model families; useful edit transfer across models is not established.
- **Evidence boundary / 证据边界:** Execution infrastructure for supplied interventions, not autonomous capability discovery. The hook comparison uses one fixed prompt across three generation lengths.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Physics2Weight](https://arxiv.org/html/2611.12954v1)

- **Model / 对象:** Small networks for heat, advection, Burgers and Allen-Cahn PDEs; Claude Opus 5.5 writes architectures and weights.
- **Intervention / 干预:** Physics-constrained prompts, architecture editing and five refinement rounds using external residual/constraint feedback without reference solutions.
- **Reported outcome / 结果:** Lower relative solution error than the tested PINN baseline on four PDEs; near-machine precision on heat/advection, but worse PDE residuals on nonlinear problems.
- **Comparisons / 对照:** PINN, direct WSP, and prompting/architecture/refinement ablations; medians of three runs.
- **Old capability / 保持:** Constructs task-specific solutions; prior-capability retention is not evaluated.
- **Transfer / 迁移:** Separate constructions for four equations; unchanged executable-program transfer across trained hosts is not shown.
- **Evidence boundary / 证据边界:** Architecture changes embed analytical structure. For one Burgers run, residual MSE rises from 5.45e-2 to 6.6e9 on a finer grid; low solution error does not certify physical consistency.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [WSP for Medical Imaging](https://arxiv.org/html/2611.12066v1)

- **Model / 对象:** LeNet-style CNNs with at most 7,000 weights on seven 28x28 medical-imaging classification tasks.
- **Intervention / 干预:** Opus 5.5 and GPT-6 Astra write weights in one reply without tools, images or task-specific training.
- **Reported outcome / 结果:** Mean MedMNIST test AUC is 0.719/0.711; both beat zero-shot MedSigLIP on 5/6 tasks, but Adam with 256 labels wins on all six (mean 0.828).
- **Comparisons / 对照:** Zero-shot MedSigLIP and the same CNN architecture trained with Adam at different label budgets; three calls per LLM/task.
- **Old capability / 保持:** Constructs new classifiers; retention of a pretrained model is not evaluated.
- **Transfer / 迁移:** Seven task-specific constructions, not reuse of a fixed edit program on independent hosts.
- **Evidence boundary / 证据边界:** Astra reaches 0.136 AUC on SynthUterus. Public-dataset prior knowledge, tiny images, and upsampled inputs/untuned prompts for MedSigLIP constrain comparisons; no clinical deployment claim.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [WSP-Scope](https://arxiv.org/abs/2611.09382)

- **Model / 对象:** Qwen3.5-0.8B and Qwen3.5-9B; 7 benchmarks
- **Intervention / 干预:** 16 weight-editing trajectories with localized parameter interventions and held-out evaluation.
- **Reported outcome / 结果:** On held-out tests, gains up to +29.45 pp MATH-500, +4.42 GPQA Diamond, +36.72 IFEval and +17.11 SciBench; one MATH result edits 1,023 parameters.
- **Comparisons / 对照:** Multi-benchmark, two model sizes, multiple editing trajectories; 6/16 retain original weights when candidates fail validation.
- **Old capability / 保持:** Selected math-edited model improves other benchmarks; global original-capability preservation is not established.
- **Transfer / 迁移:** Cross-task changes shown on the same checkpoint; executable program reuse across independent hosts not shown.
- **Evidence boundary / 证据边界:** Highly variable trajectory outcomes; improvements do not by themselves establish previously missing capabilities.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Can an LLM Actually Reason about Weights?](https://arxiv.org/abs/2611.08070)

- **Model / 对象:** Small CNNs (~125K parameters) on five vision datasets, read by Claude Opus 5.5
- **Intervention / 干预:** Presents every weight without tools, forward passes, or class names and audits inferred training/data properties.
- **Reported outcome / 结果:** Reports accurate local computations but multiple erroneous semantic/dataset identifications, including label-permutation failures.
- **Comparisons / 对照:** Label permutations, alternative datasets and verification of selected reasoning claims.
- **Old capability / 保持:** Not an editing or retention study.
- **Transfer / 迁移:** No weight-program portability demonstrated.
- **Evidence boundary / 证据边界:** Mostly exploratory single runs, with no direct forward-pass validation of tracing claims.
- **Gradient-free / 免梯度:** Not assessed · **Source level / 来源类型:** preprint

### [IWIBench](https://arxiv.org/abs/2611.08647)

- **Model / 对象:** Typically Gemma 3 4B IT as target, edited by larger models
- **Intervention / 干预:** Benchmark with ten text-editing objectives, four bounded weight read/write tools and finite rollout budgets.
- **Reported outcome / 结果:** Editor success differs sharply by model and objective; structured response had no successful solution and answer-length control only one.
- **Comparisons / 对照:** Same target compared before and after patch in a clean validator; capability preservation part of task evaluation.
- **Old capability / 保持:** Benchmarks aim to preserve other abilities; no universal no-regression result can be inferred from the abstract.
- **Transfer / 迁移:** Evaluates editor performance across objectives, not portability of executable programs to new hosts.
- **Evidence boundary / 证据边界:** Measures intra-weight editing performance, not broad new-capability installation for all task types.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [WeightLoop](https://arxiv.org/abs/2611.07319)

- **Model / 对象:** Deployed prediction/recommendation models in offline experimental-feedback replay
- **Intervention / 干预:** Fixed LLM writes bounded reusable update program; observed measurements select and persist weight edits without gradient retraining.
- **Reported outcome / 结果:** Targeted edits improve mean ranking utility in seven of eight endpoint-budget settings (all eight versus random edits) and mean final discovery across three sequential tasks.
- **Comparisons / 对照:** Random-edit comparison and endpoint-budget analyses in offline replay.
- **Old capability / 保持:** Maintains inference interface; evidence of broad old-capability retention is not established in the abstract.
- **Transfer / 迁移:** Repeated updates without further LLM calls are reported, but cross-host program portability not established.
- **Evidence boundary / 证据边界:** Offline replay is not prospective wet-lab validation; task-specific improvements are not proof of general RSI.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Orbit Audits](https://arxiv.org/abs/2611.05798v2)

- **Model / 对象:** Neural-field weight readers: 480 shape and 1,000 MNIST ReLU fields, 9,600 adapted CIFAR10 SIRENs, and the official 60,000-field CIFAR10 corpus with released HiddenProbe and ProbeGen configurations; LLM readers gpt-6-astra and gpt-6.1-sol on 60 shape origins, plus open next-token controls (SmolLM2-360M-Instruct to Qwen3.5-27B).
- **Intervention / 干预:** Audits trained and LLM readers under function-preserving transformations (neuron permutation, positive ReLU rescaling, whole-period sine-bias shifts, compensated sign flips), checks field preservation numerically, and reports accuracy with paired prediction disagreement. Adds phase- and sign-invariant controls, canonicalization and two-sided repeated sampling. No weights are installed.
- **Reported outcome / 结果:** On 10,000 official CIFAR10 test origins, one-period bias shifts change 7.3% of HiddenProbe predictions while accuracy falls only 0.23 points; three-period shifts change 22.0% and cut accuracy from 57.8% to 54.4%. ProbeGen is unchanged. On MNIST, complete canonical hidden features reach 38.7%, versus 81.5% when explicitly composed into field outputs.
- **Comparisons / 对照:** Output-only readers (an 81-query ridge reader at 100.0% on shapes; ProbeGen), matched HiddenPhase and HiddenGram controls, augmentation, permutation-only conditions, a reconstructed-image CNN (44.1% in the adapted CIFAR10 study), redacted-weight and explicit-cue prompts, and original-input repeats for LLM readers.
- **Old capability / 保持:** Not an editing study; no reader or host skill is edited. Preservation here refers to the visual function: every transformed field is checked numerically before reading, and the official-corpus fields all pass an FP64 gate.
- **Transfer / 迁移:** No edit transfer. The adapted-reader failure (61.6% of HiddenProbe predictions change under one-period shifts) shrinks to 7.3% in one released configuration per method. A pilot reading separate fits of the same image meets neither pre-specified expansion criterion.
- **Evidence boundary / 证据边界:** Preprint audit of readers, not capability installation. Scope is shallow ReLU and two-hidden-layer SIREN fields; mechanistic controls use adapted readers, feature-location comparisons are not capacity-matched, and the official audit retrains released 60-epoch recipes with three seeds, not an exact replication of the published 30-epoch recipe. In the prospective 720-response LLM study on 60 origins, accuracy falls from 88.3% to 81.1% (gpt-6-astra) and 86.7% to 79.4% (gpt-6.1-sol), yet response-law tests give Holm-adjusted p = 0.162 with only 9 and 13 informative origins; nonrejection is not invariance.
- **Gradient-free / 免梯度:** Not assessed · **Source level / 来源类型:** preprint

### [Can LLMs Debug Robots by Editing Their Weights?](https://arxiv.org/abs/2611.09376)

- **Model / 对象:** π0.5 VLA
- **Intervention / 干预:** Edit 65 token embedding rows using a budgeted forward/simulator feedback, without gradients.
- **Reported outcome / 结果:** Held-out paraphrases: 86.3% → 92.0% on 765 episodes (best of 3 sessions).
- **Comparisons / 对照:** Matched random-direction edits do not help; 12 of 13 further proposed robot edits rejected.
- **Old capability / 保持:** 430 non-target episodes show no outcome changes.
- **Transfer / 迁移:** Not demonstrated.
- **Evidence boundary / 证据边界:** Evidence is lexical instruction-grounding repair, not acquisition of missing robot skills.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

### [Distilling Instructions into Weights: Closed-Form Edits Fix a Robot Policy's Misreading](https://arxiv.org/abs/2611.11894)

- **Model / 对象:** π0.5 VLA
- **Intervention / 干预:** Distil the effect of a known-good reworded instruction into MLP weights using closed-form updates.
- **Reported outcome / 结果:** 27/128 → 106/128 successful episodes on paired held-out seeds.
- **Comparisons / 对照:** Equal-sized random-direction update and other intervention sites; paired unedited reruns.
- **Old capability / 保持:** Two other tasks improve, no detectable harm on remaining 13 in reported test.
- **Transfer / 迁移:** A 0.16%-parameter variant retains much of the effect; cross-host transfer not established.
- **Evidence boundary / 证据边界:** Repairs an existing instruction-following capability; seven blind editors rarely succeeded without the rewording clue.
- **Gradient-free / 免梯度:** Yes · **Source level / 来源类型:** preprint

## Other direct-WSP entries / 尚待逐篇核对实证信息

These entries have bibliographic metadata but their outcomes, controls and retention evidence are not yet extracted. Missing values must not be interpreted as negative findings.

下列条目已编目，但证据字段尚未逐篇核对；缺失不代表实验失败。

| Work | Source type | Verification status |
| --- | --- | --- |
| [Systematic WSP Study](https://arxiv.org/abs/2612.48142) | preprint | Metadata only / 未审查结果 |
| [Transferless Transfer Learning](https://arxiv.org/abs/2612.47920) | preprint | Metadata only / 未审查结果 |
| [MapWSP](https://arxiv.org/abs/2612.45923) | preprint | Metadata only / 未审查结果 |
| [ForesightEdit](https://arxiv.org/abs/2612.45929) | preprint | Metadata only / 未审查结果 |
| [V2W](https://arxiv.org/abs/2612.46069) | preprint | Metadata only / 未审查结果 |
| [wsp-compiler](https://arxiv.org/abs/2612.46094) | preprint | Metadata only / 未审查结果 |
| [Agentic Weight Programming](https://arxiv.org/abs/2612.44735) | preprint | Metadata only / 未审查结果 |
| [Counterfactual Unlearning](https://arxiv.org/abs/2612.44693) | preprint | Metadata only / 未审查结果 |
| [When Agents Rewrite Weights](https://arxiv.org/abs/2612.44245) | preprint | Metadata only / 未审查结果 |
| [LAW](https://arxiv.org/abs/2612.45610) | preprint | Metadata only / 未审查结果 |
| [QwenQPU](https://arxiv.org/abs/2612.44012) | preprint | Metadata only / 未审查结果 |
| [Writing Features](https://arxiv.org/abs/2612.41919) | preprint | Metadata only / 未审查结果 |
| [LoopedWSP](https://arxiv.org/abs/2612.41432) | preprint | Metadata only / 未审查结果 |
| [WSP4VLA](https://arxiv.org/abs/2612.41035) | preprint | Metadata only / 未审查结果 |
| [Autonomous Detector Discovery](https://arxiv.org/abs/2612.43164) | preprint | Metadata only / 未审查结果 |
| [WSP Unlearning Strength](https://arxiv.org/abs/2612.37502) | preprint | Metadata only / 未审查结果 |
| [WSP Knowledge Editing](https://arxiv.org/abs/2612.36214) | preprint | Metadata only / 未审查结果 |
| [WEAVER](https://arxiv.org/abs/2612.37432) | preprint | Metadata only / 未审查结果 |
| [What Do LLM-Written Weights Add?](https://openreview.net/forum?id=YSli0EYx9X) | manuscript | Metadata only / 未审查结果 |
| [Label Bias over Visual Evidence](https://openreview.net/forum?id=ulQTu6Vac0) | manuscript | Metadata only / 未审查结果 |
| [WSP on Biological Sequence Models](https://doi.org/10.64898/2026.12.10.772379) | preprint | Metadata only / 未审查结果 |
| [WSP in Accounting](https://doi.org/10.2139/ssrn.7753408) | preprint | Metadata only / 未审查结果 |
| [Unseen Token Editing](https://arxiv.org/abs/2612.17823) | preprint | Metadata only / 未审查结果 |
| [Sim-to-Real Policy Repair](https://arxiv.org/abs/2612.17806) | preprint | Metadata only / 未审查结果 |
| [ALTER](https://arxiv.org/abs/2612.16706) | preprint | Metadata only / 未审查结果 |
| [UnWSP](https://arxiv.org/abs/2612.16657) | preprint | Metadata only / 未审查结果 |
| [DriveSurgeon](https://arxiv.org/abs/2612.16385) | preprint | Metadata only / 未审查结果 |
| [WSP Misalignment Audit](https://arxiv.org/abs/2612.15908) | preprint | Metadata only / 未审查结果 |
| [From Diagnosis to Repair](https://arxiv.org/abs/2612.14947) | preprint | Metadata only / 未审查结果 |
| [EDIT](https://arxiv.org/abs/2612.14417) | preprint | Metadata only / 未审查结果 |
| [Vision Weight-Space Reasoning](https://arxiv.org/abs/2612.13259) | preprint | Metadata only / 未审查结果 |
| [AgentMimic](https://arxiv.org/abs/2612.12289) | preprint | Metadata only / 未审查结果 |
| [NeuralOS](https://arxiv.org/abs/2612.11933) | preprint | Metadata only / 未审查结果 |
| [AWE-bench](https://arxiv.org/abs/2612.06726) | preprint | Metadata only / 未审查结果 |
| [Weights2Fix](https://arxiv.org/abs/2612.05434) | preprint | Metadata only / 未审查结果 |
| [Spec2Weights](https://arxiv.org/abs/2611.34711) | preprint | Metadata only / 未审查结果 |
| [Weight-Space Programming of JEPA World Models](https://www.alphaxiv.org/abs/2611.wsp-jepa) | manuscript | Metadata only / 未审查结果 |
| [WSP for Policies](https://arxiv.org/abs/2611.11604) | preprint | Metadata only / 未审查结果 |
| [WSP for Quantum Circuits](https://arxiv.org/abs/2611.11537) | preprint | Metadata only / 未审查结果 |
| [WSP for Mathematical Optimization](https://arxiv.org/abs/2611.09559) | preprint | Metadata only / 未审查结果 |
| [Zero-Shot Game WSP](https://arxiv.org/abs/2611.09271) | preprint | Metadata only / 未审查结果 |
| [Clinical Network Audits](https://arxiv.org/abs/2611.05341) | preprint | Metadata only / 未审查结果 |

## How to read this matrix / 如何理解证据

- **Repair vs installation:** repairing existing behavior does not prove new capability acquisition.
- **Preservation:** absence of regression reports is not evidence of retention.
- **Portability:** fixed numeric deltas differ from rerunning a program on a new host.
- **Sequence:** one update does not establish long-horizon accumulation.
- **Evidence level:** a preprint, repository or blog label says what was reported, not what was independently confirmed.
<!-- AUTO:END evidence -->
