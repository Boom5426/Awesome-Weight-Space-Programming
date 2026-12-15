# Literature update — 2026-12-15

Compared the December 14 watch issue and external reading lists against the canonical catalog. Added 14 direct studies and one related baseline. These summaries are based on abstracts, not independent replication or completed full-text evidence audits. All are arXiv preprints. A gradient-free editing stage does not imply that an entire pipeline avoids training.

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
