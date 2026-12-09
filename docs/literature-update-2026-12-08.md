# Literature update, 8 December 2026

This round adds 18 entries and moves seven catalogued papers to their latest arXiv versions. The additions are ten
direct-WSP papers, two related repair baselines, one weight-centric paper and five reports. One of the direct papers,
Bench-DoReMi, was suggested by its first author in
[#21](https://github.com/Boom5426/Awesome-Weight-Space-Programming/pull/21); the record here is that suggestion checked
against the paper and corrected where noted below. Full fields for every entry are in
[entries.json](../data/entries.json) and the [evidence matrix](wsp-evidence.md).

All additions are preprints or reports, not peer-reviewed publications. "Source-checked" means the primary report was
read, not that its results were reproduced.

## Search

- **Watch.** `scripts/watch.py` for 26 November to 8 December: arXiv (6 records that mention WSP and 7 adjacent hits),
  Zenodo (17 records), GitHub (53 new repositories that name the topic, 46 that mention it only in a README) and
  revision, title, venue and code-link signals for catalogued papers. The 7 December digest
  ([#20](https://github.com/Boom5426/Awesome-Weight-Space-Programming/issues/20)) is covered by this review.
- **Community.** Open issues and pull requests.

Each arXiv candidate was read in full (arXiv HTML), and each Zenodo report from its attached PDF. Every number in a
record was checked against the source text. Code links were checked with the GitHub search API and the repository
README.

## Additions

| Entry | Placement | What is recorded |
| --- | --- | --- |
| [BioWSP](https://arxiv.org/abs/2612.10537) | Direct, synthesize | From a task card and no training examples, Claude Opus 5.5 and GPT-6 Astra write every weight of compact predictors for 74 biomedical tasks (888 runs). Written models beat the best expert rule on 41 and 45 of 49 tasks; datasets are public, so recall of published results is possible. No code link. |
| [CoreTab](https://arxiv.org/abs/2612.01168) | Direct, synthesize | Claude Opus 5.5 writes sparse ReLU networks (median 238 weights) for the 30 TabArena binary tasks under a contract that bans fitting. Median ROC-AUC 0.831, level with EBM and default CatBoost; TabPFN-3.5 is better on 27 of 30. Called CoreWSP in the paper body and repository. |
| [LLM-Written CXR Weights](https://arxiv.org/abs/2612.08165) | Direct, synthesize | LLM-written pneumonia classifiers on pediatric chest X-rays (AUROC 0.847 and 0.859) beat matched random search, but a fixed edge-filter bank with no LLM reaches 0.893. Image size alone separates the classes. |
| [Patch, Don't Retrain](https://arxiv.org/abs/2612.10458) | Direct, repair | Claude Opus 5.5 agents write ten Git-style patches to a 450M SmolVLA policy, raising held-out success from 15/60 to 49/60; the held-out placements were reused across rounds, and there is one checkpoint, task and run. |
| [WSP-Weather](https://arxiv.org/abs/2612.11187) | Direct, repair | LLM students insert closed-form residual modules into frozen SFNO, Pangu-Weather and FourCastNet models; on held-out 2020, SFNO seasonal T2m error falls 76% and FourCastNet's stable rollout grows from 7.9 to 101.6 days. One run per architecture with an unnamed LLM. |
| [RV-WSP](https://arxiv.org/abs/2612.07010) | Direct, repair | A numerical program (no LLM) ridge-fits the ten class-answer rows of two small VLMs. Six of eight model–task averages beat base, but rank-8 LoRA wins all eight main comparisons. |
| [PolicyPolish](https://arxiv.org/abs/2612.02938) | Direct, repair | Claude Fable 5.2 edits twelve PPO-trained optical-network policies, cutting blocking probability 20% to 43%. Short single-author paper; three runs per policy and no non-LLM edit-search baseline. |
| [Autonomous Safety Control](https://arxiv.org/abs/2612.05484) | Direct, repair | A dual-use study of agents that weaken and restore safety behaviour in Qwen3.5-2B by forward-pass search; open-weight editors beat static Ortho and MEMIT edits in most runs. One session per configuration; edited weights are withheld. Recorded at the level of its abstract and tables. |
| [Inference-Configuration Check](https://arxiv.org/abs/2612.05890) | Direct, evaluate | A preregistered re-evaluation of the *Sparks* Qwen3.5-0.8B edit: the unedited model with thinking off recovers 82% of the MATH-500 gain; the edit still leads by 7.85 points with thinking on, and adds 1.60 points with thinking off. Complements Steering Out of the Loop. |
| [Bench-DoReMi](https://arxiv.org/abs/2612.04093) | Direct, evaluate | Seven LLM editors repair 65 faulty classifiers; disclosure of the fault matters more than labelled examples (46% versus 38%). Community suggestion (#21), with corrections: the two healthy controls were never given to an editor (the only healthy-model result is a 178-weight twin edited in 7 of 12 prompting runs), the side-set rule is one-sided, and 148 of 512 information-study passes are supervised output-layer refits. |
| [StratEdit](https://arxiv.org/abs/2612.04220) | Related, editing foundations | One answer-free Fisher-direction update shortens Qwen3 thinking by 57% at similar MATH accuracy. Gradient-built and LLM-free: a baseline for loop and length edits. |
| [Generator-Gap Repair](https://arxiv.org/abs/2612.00181) | Related, editing foundations | Fisher scouting and steering recover 0.39 and 0.50 of a jet tagger's gluon-rejection gap with five directions (full fine-tuning 0.55 and 0.65). Gradient-based; a repair baseline outside language models. |
| [SkillVec](https://arxiv.org/abs/2612.02295) | Weight-centric, composition | Projecting LoRA adapters off shared chat-template input directions lets six skill vectors be summed (70.5% versus 61.3% for the best merging baseline). |
| [Installed, Not Trained](https://doi.org/10.5281/zenodo.24570919) | Reports | Closed-form edits turn one delta-rule head of Qwen3.5-4B-Base into a tape machine that writes the ten-disk Tower of Hanoi solution without error. |
| [Accepting Weight-Space Repairs](https://doi.org/10.5281/zenodo.24763214) | Reports | 45 of 75 task-improving candidates break an off-target guardrail; most accepted repairs are inference-time steering, not weight files. |
| [WSP of LoRA Adapters](https://doi.org/10.5281/zenodo.24816051) | Reports | Ridge-fitted LoRA readouts speed up early training; whole written adapters trail training. One run per arm. |
| [Written, Not Trained](https://doi.org/10.5281/zenodo.24950205) | Reports | Agents rewrite a small bearing-fault network from one missed fault window and beat gradient and prototype rivals on clean CWRU; with twenty cases, fine-tuning ties or wins. |
| [Handwritten Weights](https://doi.org/10.5281/zenodo.24713989) | Reports | Hand-written circuits and edits teach stories15M addition and capitals; one model, one session and no baseline methods. |

## Revisions

| Entry | Version | Change |
| --- | --- | --- |
| [FWSP](https://arxiv.org/abs/2611.34612) | v4, 2026-12-07 | Rewritten around external suites: on 14 public OpenWSP edit tasks a fixed adapter averages 86.49 against 77.93 quoted for GPT-6.1 Sol, and as agent tools it lifts Kimi-K3.1 from 10.33 to 65.66. Evidence fields rewritten. The repository named in v4 is still not public, so no code link is recorded. |
| [Autonomous Parameter Surgery](https://arxiv.org/abs/2611.27920) | v2, 2026-12-03 | New appendices; headline numbers unchanged. The record now names the editor (DeepSeek-V4.1-Flash), gives per-run ranges, mechanism findings, cost and per-task preservation, and notes that no human-designed editor runs in the same harness. |
| [Blind Deployment-Fault Repair](https://arxiv.org/abs/2611.28781) | v2, 2026-12-06 | Retitled "Where Does Weight-Space Programming Help in Repairing Vision Models?"; adds a fifth network, GPT-6.2-Astra as a second agent, and programs the agents wrote in advance, which repair at most 19 of 45 segmentation models against 40 and 45 for the agents. |
| [Orbit Audits](https://arxiv.org/abs/2611.05798) | v2, 2026-11-13 | Retitled "Function-Preserving Audits of Visual Weight Readers"; the abstract now reports numbers, and the paper adds CIFAR10 SIREN studies and LLM readers. The record previously had no version pin and now pins v2. |
| [Language Models Can Rewrite Their Own Weights](https://arxiv.org/abs/2611.21885) | v3, 2026-12-02 | No new experiments and headline numbers unchanged; the abstract is rewritten and several v1 disclosures are dropped (session 1's edit is not significant, p = 0.25). The record now pins v3 and states per-session results from the tables: the +6.6 points come from one session, and 'accuracy only rises' tracks three independent edits. |
| [BaseRSI](https://arxiv.org/abs/2611.24578) | v2, 2026-12-01 | Standard deviations only; recorded numbers unchanged. |
| [Self-Upgrading Embodied Agents](https://arxiv.org/abs/2611.31117) | v2, 2026-12-02 | Text unchanged. |

Code links were added to Recovery-Aware Task Weighting and Balanced Random Regrouping (named in their v2), and the
formal venues of Autoregressive Parameter Generation (*TMLR* 2026) and Nonuniform LoRA Ranks (NeurIPS 2026 Workshop
on Neural Network Artifacts) are now recorded. These metadata changes were committed first, on 8 December.

## Not added

- [Gate Presence Is Not a Safety Invariant](https://arxiv.org/abs/2612.08369): a GRPO-trained editor changes an agent
  harness's code gates, not model weights.
- Zenodo records excluded as outside WSP or with weight editing as a minor arm: 24682681 (decentralised MoE
  training), 24812021 (persona stance study), 24867717 (context-harness optimisation) and 24861227 (document-image
  attacks).
- Zenodo records deferred: 24667114 and 24667094 (no attached manuscript), 24746619 (exploratory, its own gate
  failed), 24640320 (WSP results only on a toy network), 24578746 (early scoping review), 24915405 and 24971472
  (software releases), 24971533 (no controlled evaluation) and 24983008 (posted on the review day).
- New GitHub repositories are mostly course projects and replications without a written report. CoreWSP is linked
  from CoreTab.

All decisions are recorded in [config/watch_reviewed.json](../config/watch_reviewed.json), so the watch stops
listing them. Start Here is unchanged.
