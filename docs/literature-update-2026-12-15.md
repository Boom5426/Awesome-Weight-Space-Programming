# Literature update — 2026-12-15

Compared the December 14 watch issue and external reading lists against the canonical catalog. Added 14 direct studies, one related baseline, and the weight-space foundation model Theta. These summaries are based on abstracts, not independent replication or completed full-text evidence audits. The original 15 studies are arXiv preprints; Theta is a first-party technical blog, not peer-reviewed. A gradient-free editing stage does not imply that an entire pipeline avoids training.

## Weight-space foundation model

- [Theta: A Foundation Model of Neural Networks](https://weightspacelabs.ai/theta/) (2026-12-08; weight-centric / generation): Conditional VAE trained on 50,000 model checkpoints; 256-weight tokens to 128-dimensional latents, frozen-decoder latent optimization, reconstructed and refined networks. [Code](https://github.com/weightspacelabs/theta) · [Model](https://huggingface.co/weightspacelabs/theta-3B). Its results do not establish natural-language-controlled generation of arbitrary new model capabilities. Checkpoint and code are public, while the writeup is a technical blog.

## New records

- [Unseen Token Editing](https://arxiv.org/abs/2612.17823) (2026-12-11; direct / repair): Reports modest gains for word-level representations but not for pretrained or subword representations.
- [Sim-to-Real Policy Repair](https://arxiv.org/abs/2612.17806) (2026-12-11; direct / repair): Compares policy repair with fine-tuning under simulated dynamics shifts and evaluates a physical Spot robot.
- [ALTER](https://arxiv.org/abs/2612.16706) (2026-12-10; direct / install): Uses gradient-based LoRA to learn new skills before agent-programmed retention edits; not wholly gradient-free learning.
- [UnWSP](https://arxiv.org/abs/2612.16657) (2026-12-10; direct / repair): Evaluates feedback-guided concept erasure and retention, including a no-feedback comparison.
- [DriveSurgeon](https://arxiv.org/abs/2612.16385) (2026-12-10; direct / repair): Reports held-out simulated driving repair and checks for regressions on ordinary routes.
- [WSP Misalignment Audit](https://arxiv.org/abs/2612.15908) (2026-12-09; direct / read): Studies model-integrity risks and collateral performance degradation.
- [From Diagnosis to Repair](https://arxiv.org/abs/2612.14947) (2026-12-09; direct / evaluate): Compares multiple editors on MNIST and Fashion-MNIST; targeted fine-tuning is comparable under a restricted-edit condition.
- [EDIT](https://arxiv.org/abs/2612.14417) (2026-12-09; direct / repair): Investigates direct changes to deployed locomotion policies without retraining.
- [Vision Weight-Space Reasoning](https://arxiv.org/abs/2612.13259) (2026-12-08; direct / read): Compares compact weight representations for reasoning about vision models and constructing small classifiers.
- [AgentMimic](https://arxiv.org/abs/2612.12289) (2026-12-08; direct / install): Uses weight editing and simulation feedback for humanoid policy transfer, with physical H2 tests.
- [NeuralOS](https://arxiv.org/abs/2612.11933) (2026-12-07; direct / verify): Defines removal against fresh installation of surviving requests and tests exact replay rather than subtracting stale updates.
- [AWE-bench](https://arxiv.org/abs/2612.06726) (2026-12-04; direct / evaluate): Reports rare strict success and limited repeatability across editor runs.
- [Weights2Fix](https://arxiv.org/abs/2612.05434) (2026-12-03; direct / repair): Studies repair, compression and adaptation of infrastructure segmentation networks with matched-budget controls.
- [Spec2Weights](https://arxiv.org/abs/2611.34711) (2026-11-25; direct / verify): Studies correctness certificates and failure boundaries for small networks written from specifications.
- [WeFix](https://arxiv.org/abs/2612.18990) (2026-12-11; related foundation): Closed-form debiasing using interpretable localization; an adjacent method rather than evidence of unrestricted agent-authored programming.

## Review boundaries

- Weight Space Misfolding (2612.17230) remains a candidate pending inspection of its empirical scope; a hypothetical risk alone does not qualify for the main list.
- Zenodo reports and GitHub-only demos in the watch issue require separate source and duplication checks.
- New direct entries are metadata-only in the evidence matrix until detailed evidence extraction. Start Here remains unchanged.

## Contributor follow-up: MSP-Bench (PR #26)

- Added [MSP-Bench](https://arxiv.org/abs/2612.20369) from [PR #26](https://github.com/Boom5426/Awesome-Weight-Space-Programming/pull/26) as a Direct WSP benchmark (architecture plus weight edits). The contribution was applied to current main rather than merging generated pages based on an obsolete catalog snapshot.
- According to the first-party [code and per-run record](https://github.com/dengzhe-hou/Model-Space-Programming), the benchmark has 16 controlled tasks and seven native cases; on 11 architecture/joint tasks, coding agents passed between 5 and 28 of 33 runs each. Fixed-architecture baselines cannot express architecture changes by construction. Track B held-out targets are publicly released; full infrastructure remains lab-dependent. No independent replication is claimed.
