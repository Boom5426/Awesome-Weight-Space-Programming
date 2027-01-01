# Literature update — 2027-01-01

**Scope:** 27 new entries (17 direct WSP, five related studies, five weight-centric studies); one existing LoopedWSP technical-blog entry moved to Direct WSP and linked to its newly posted arXiv manuscript. Total canonical records: 381; Direct WSP: 152. No duplicate record was created for LoopedWSP.

**Evidence protocol:** First public dates, titles and methods were checked against the authors' arXiv abstract/HTML pages and, where linked, first-party repository READMEs. **New records are tagged `metadata_only`** in the evidence matrix. A metadata check is not a full-paper audit or independent reproduction. No newly listed study is labeled peer-reviewed merely because its preprint mentions a conference.

## Direct WSP: 17 additions

| Work | arXiv | Role and decision |
| --- | --- | --- |
| A Systematic Study into Weight-Space Programming | [2612.48142](https://arxiv.org/abs/2612.48142) | Direct / evaluate: systematic read/write comparisons; trained models remain stronger. |
| Weight-Space Programming as Compilation | [2612.46094](https://arxiv.org/abs/2612.46094) | Direct / synthesize: deterministic code-to-weights, formal checks; distinct from LLM-generated floats. |
| V2W | [2612.46069](https://arxiv.org/abs/2612.46069) | Direct / synthesize: physical vision-guided dexterous robot control; limited hardware task scope. |
| Self-Editing of Small Open-Weight LMs | [2612.45929](https://arxiv.org/abs/2612.45929) | Direct / install: trial forward passes and retrospective edit feedback on classification tasks. |
| Evaluating Fluency and Knowledge Transfer | [2612.45923](https://arxiv.org/abs/2612.45923) | Direct / evaluate: perplexity can improve without task-level transfer. |
| LAW: Directly Construct Neural Robot Policies | [2612.45610](https://arxiv.org/abs/2612.45610) | Direct / synthesize: frozen policy construction; report separately from gradient-augmented score. |
| When Agents Can Rewrite Model Weights | [2612.44245](https://arxiv.org/abs/2612.44245) | Direct / evaluate: 48 matched editor sessions, thinking-off baseline and limited new reasoning gains. |
| QwenQPU | [2612.44012](https://arxiv.org/abs/2612.44012) | Direct / install: classical quantum simulator compiled into a language model; external Qiskit is faster. |
| Writing Features, Struggling to Classify | [2612.41919](https://arxiv.org/abs/2612.41919) | Direct / evaluate: useful early features but head calibration remains poor. |
| WSP4VLA | [2612.41035](https://arxiv.org/abs/2612.41035) | Direct / install: distinguishes rerunning a program from reusing numeric delta; tests retention. |
| Which Weights Should Change, and by How Much? | [2612.37502](https://arxiv.org/abs/2612.37502) | Direct / evaluate: edit localization succeeds more often than magnitude calibration. |
| Defeating the Backdoor-Defense Playbook | [2612.37432](https://arxiv.org/abs/2612.37432) | Direct / verify: high-level WSP security assessment; no procedural attack instructions recorded here. |
| WSP as Knowledge Editing | [2612.36214](https://arxiv.org/abs/2612.36214) | Direct / evaluate: agents often reuse familiar editing methods rather than discover new mechanisms. |
| Agentic Weight Programming | [2612.44735](https://arxiv.org/abs/2612.44735) | Direct / install: safety-constrained, activation-informed task adaptation. |
| Forget as if Never Learned | [2612.44693](https://arxiv.org/abs/2612.44693) | Direct / repair: fact-level counterfactual unlearning through an LLM agent. |
| Autonomous Discovery Agent | [2612.43164](https://arxiv.org/abs/2612.43164) | Direct / read: 229 candidate diffusion-model hallucination detectors; validation selects the final one. |
| Transferless Transfer Learning | [2612.47920](https://arxiv.org/abs/2612.47920) | Direct / install: deterministic closed-form cross-architecture skills, not LLM-authored programs. |

## Existing record upgraded

[LoopedWSP](https://arxiv.org/abs/2612.41432) was previously listed only as a [technical blog](https://mbzuai-oryx.github.io/LoopedWSP/). Its source is now the December 24 arXiv preprint and code repository. It remains **one** canonical entry. It encodes *known* iterative algorithms and therefore does not show learning unknown functions without data.

## Related / weight-centric: 10 additions

| Work | arXiv | Track | Why not Direct WSP? |
| --- | --- | --- | --- |
| Super-Resolution under Unknown Degradations | [2612.44284](https://arxiv.org/abs/2612.44284) | Related editing | All 26 evaluated edits perform gradient fine-tuning; LLM authors program and diagnosis. |
| Cross-Species Aging Clocks | [2612.41682](https://arxiv.org/abs/2612.41682) | Related editing | Supervised closed-form fit and human-retention constraint; no LLM editor tested. |
| ParaGen-Bench | [2612.31592](https://arxiv.org/abs/2612.31592) | Weight generation | Benchmarks learned parameter generation, not agent-authored executable edits. |
| LoRA Parameter Generation | [2612.32552](https://arxiv.org/abs/2612.32552) | Weight generation | Reviews trained LoRA generators and unseen-task limits. |
| Weight-Space 3D Localization | [2612.49149](https://arxiv.org/abs/2612.49149) | Weight reading | Supervised NeRF weight reader, not weight programming. |
| Theory of Sparse Weight Editing | [2612.41978](https://arxiv.org/abs/2612.41978) | Structured weights | Coordinate-dependence and editability theory. |
| LoopEdit | [2612.48787](https://arxiv.org/abs/2612.48787) | Related editing | Optimization-driven loop repair, not free-form LLM weight programming. |
| The Scalpel Edit | [2612.40698](https://arxiv.org/abs/2612.40698) | Related editing | Least-squares production ranker adaptation. |
| Sparse Importance Is Not a Sparse Decomposition | [2612.00458](https://arxiv.org/abs/2612.00458) | Structured weights | Mechanism interpretability and parameter-routing audit. |
| Behavioral Control and Capability Transfer | [2612.45750](https://arxiv.org/abs/2612.45750) | Related editing | Closed-form activation-based edits with negative side effects, not LLM-authored WSP. |

## Deferred / not counted

Additional adjacent arXiv entries flagged in [watch #34](https://github.com/Boom5426/Awesome-Weight-Space-Programming/issues/34) and the prior reviewed queue (including Spectral Re-Basin, the Neural Thickets merging follow-up, and related parameter-generation reports) require stronger source confirmation or a dedicated track review. We did not equate a submission to a conference acceptance.

## Editorial checks

- No duplicate canonical arXiv URLs or IDs for new papers; LoopedWSP reclassified in place.
- English/Chinese displays share stable labels and links. The generated evidence matrix keeps all new direct studies under **metadata-only**, not fabricated full-text extraction.
- The interactive catalog, landscape, bilingual README and companion weight-centric files are generated from canonical entries.


## Display and code-link cleanup

The public bibliography now follows the repository's compact entry style: short labels, two topical tags, paper links and one brief evidence-focused clause. Official code repositories are linked with live GitHub Stars badges where verified. The [Systematic WSP repository](https://github.com/Jiawen-Dai/Systematic-Study-WSP) is linked but explicitly notes that code is coming soon; [ParaGen-Bench](https://github.com/ResurrectionV/ParaGen-Bench) and [WSPSR](https://github.com/lizhuangzi/WSPSR) provide public implementations. A project website or an independent audit repository is not mislabeled as the paper's code.
