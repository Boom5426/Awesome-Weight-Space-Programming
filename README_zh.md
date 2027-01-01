<h1 align="center">Awesome Weight-Space Programming</h1>

<p align="center">
  <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome" /></a>
  <a href="https://github.com/Boom5426/Awesome-Weight-Space-Programming/stargazers"><img src="https://img.shields.io/github/stars/Boom5426/Awesome-Weight-Space-Programming?style=flat-square&logo=github&label=Stars" alt="GitHub stars" /></a>
  <a href="https://github.com/Boom5426/Awesome-Weight-Space-Programming/commits/main"><img src="https://img.shields.io/github/last-commit/Boom5426/Awesome-Weight-Space-Programming?style=flat-square&logo=github&label=Updated" alt="Last update" /></a>
  <a href="README.md"><img src="https://img.shields.io/badge/Language-English-0B6E99?style=flat-square&logo=googletranslate&logoColor=white" alt="English" /></a>
  <a href="README_zh.md"><img src="https://img.shields.io/badge/%E8%AF%AD%E8%A8%80-%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-24B6A6?style=flat-square&logo=googletranslate&logoColor=white" alt="简体中文" /></a>
</p>


**权重空间编程（Weight-Space Programming, WSP）** 研究语言模型及其他推理智能体如何借助可执行的流程，直接读取、构建和修改神经网络权重。本仓库跟踪直接的 WSP 研究，并把神经程序编译、超网络和成熟的模型编辑方法单独列为相关基础，与直接 WSP 明确区分。



<p align="center">
  <a href="https://boom5426.github.io/Awesome-Weight-Space-Programming/?lang=zh"><img src="https://img.shields.io/badge/Search_%26_Filter-Browse_Catalog-0B6E99?style=for-the-badge" alt="Search and filter Weight-Space Programming research" /></a>
  <a href="https://boom5426.github.io/Awesome-Weight-Space-Programming/landscape.html?lang=zh"><img src="https://img.shields.io/badge/Research_Landscape-Interactive_Map-24B6A6?style=for-the-badge" alt="Explore the interactive weight-space research map" /></a>
</p>

<p align="center">
  <sub>
    <a href="#start-here">从这里开始</a> ·
    <a href="#research-papers">直接 WSP</a> ·
    <a href="#weight-centric-inspirations">权重相关研究</a> ·
    <a href="docs/wsp-evidence.md">证据矩阵</a>
  </sub>
</p>

<a id="start-here"></a>
## 🚀 从这里开始

围绕七个核心问题精选工作；实验设计见[评估研究指南](docs/wsp-research-opportunities.md)。

| 研究问题 | 精选工作 |
| --- | --- |
| **智能体能在权重空间做什么？** | [WSP-Scope](https://arxiv.org/abs/2611.09382) [![GitHub stars](https://img.shields.io/github/stars/WSP-Scope/WSP-Scope-Project.svg?style=flat-square&logo=github&label=Stars)](https://github.com/WSP-Scope/WSP-Scope-Project) · [iWSP](https://arxiv.org/abs/2611.18114) [![GitHub stars](https://img.shields.io/github/stars/csinva/weight-space-programming-autoresearch.svg?style=flat-square&logo=github&label=Stars)](https://github.com/csinva/weight-space-programming-autoresearch) |
| **能否安装新能力并保持旧能力？** | [WeightCode](https://arxiv.org/abs/2611.25476) [![GitHub stars](https://img.shields.io/github/stars/Gen-Verse/Weight-Intelligence.svg?style=flat-square&logo=github&label=Stars)](https://github.com/Gen-Verse/Weight-Intelligence) |
| **权重程序能否跨模型迁移？** | [TowerBridge](https://arxiv.org/abs/2611.31233) |
| **实验反馈能否改进编辑？** | [HypoLoop](https://arxiv.org/abs/2611.23718) [![GitHub stars](https://img.shields.io/github/stars/limengran98/HypoLoop.svg?style=flat-square&logo=github&label=Stars)](https://github.com/limengran98/HypoLoop) · [WeightLoop](https://arxiv.org/abs/2611.07319) [![GitHub stars](https://img.shields.io/github/stars/limengran98/WeightLoop.svg?style=flat-square&logo=github&label=Stars)](https://github.com/limengran98/WeightLoop) |
| **能否修复真实部署系统？** | [Weight Coding](https://arxiv.org/abs/2611.29613) · [机器人基础模型修复](https://arxiv.org/abs/2611.31715) |
| **基础模型能否表征网络权重？** | [Theta](https://weightspacelabs.ai/theta/) [![GitHub stars](https://img.shields.io/github/stars/weightspacelabs/theta.svg?style=flat-square&logo=github&label=Stars)](https://github.com/weightspacelabs/theta) *（权重相关研究；技术博客）* |
| **有哪些代表性评测基准？** | [WeightBench](https://arxiv.org/abs/2611.18553) [![GitHub stars](https://img.shields.io/github/stars/Aayush-Marasini/WeightBench.svg?style=flat-square&logo=github&label=Stars)](https://github.com/Aayush-Marasini/WeightBench) · [WEBench](https://arxiv.org/abs/2611.37841) [![GitHub stars](https://img.shields.io/github/stars/StanfordBioinformatics/WEBench.svg?style=flat-square&logo=github&label=Stars)](https://github.com/StanfordBioinformatics/WEBench) · [OpenWSP](https://arxiv.org/abs/2611.36676) [![GitHub stars](https://img.shields.io/github/stars/MoreiraP12/OpenWSP.svg?style=flat-square&logo=github&label=Stars)](https://github.com/MoreiraP12/OpenWSP) |

*Stars 对应已核实的 GitHub 仓库并自动更新；精选不代表同行评审。HypoLoop 部分拟合使用梯度，Theta 属于相关权重研究，并非直接 WSP。*

<a id="research-papers"></a>
## 🔬 研究论文

<!-- AUTO:START direct -->
直接通过程序读取、构建或修改神经网络权重的研究，并标注方法与任务属性。

**152 篇论文与手稿** · [2026（152）](#2026)

**证据整理：** [WSP 证据矩阵](docs/wsp-evidence.md)

<a id="2026"></a>
### 🗓️ 2026 — 152 篇

- **[Systematic WSP Study]** `[Weight Reading]` `[Systematic Evaluation]` A Systematic Study into Weight-Space Programming (**arXiv 预印本 2026**) [[论文](https://arxiv.org/abs/2612.48142)] · 系统评估权重读取与写入：借助仅基于权重的 Python 计算恢复十个 CIFAR-10 类别，但依赖数据拟合的权重程序仍落后于反向传播，教师到学生的迁移也较弱.

- **[Transferless Transfer Learning]** `[Cross-Architecture]` `[Closed-Form Transfer]` Transferless Transfer Learning: Zero-Gradient Cross-Architecture Skill Compilation in Weight Space (**arXiv 预印本 2026**) [[论文](https://arxiv.org/abs/2612.47920)] · 确定性解析方法将教师分类规则免梯度写入不同架构的接收模型；优于随机对照，但对提示变化敏感，无法改善自由生成.

- **[MapWSP]** `[Perplexity]` `[Negative Transfer]` Evaluating Fluency and Knowledge Transfer in LLM Weight Editing (**arXiv 预印本 2026**) [[论文](https://arxiv.org/abs/2612.45923)] · MapWSP 在留出 WikiText-2 上最多降低困惑度 10%，但收益未迁移至其他文本与推理任务，四个编辑中三个降低下游准确率.

- **[ForesightEdit]** `[Recursive Self-Editing]` `[Forward Feedback]` Self-Editing of Small Open-Weight Language Models with Trial Forward Passes (**arXiv 预印本 2026**) [[论文](https://arxiv.org/abs/2612.45929)] · ForesightEdit 在应用候选权重程序前试运行前向计算；Qwen3.5-4B/9B 四项分类任务平均提升 12–13 个百分点，基本递归编辑为 4–7 个百分点.

- **[V2W]** `[Embodied Control]` `[Physical Rollouts]` V2W: Vision-Guided Precision Dexterous Manipulation via Weight-Space Programming (**arXiv 预印本 2026**) [[论文](https://arxiv.org/abs/2612.46069)] · 利用冻结视觉几何表征及实体反馈，智能体免梯度编写机器人控制策略；单一实体插头插入场景第五轮成功率 80.0%，第十四轮 95.5%.

- **[wsp-compiler]** `[Deterministic Compiler]` `[Verification]` Weight-Space Programming as Compilation (**arXiv 预印本 2026**) [[论文](https://arxiv.org/abs/2612.46094)] [[代码](https://github.com/ahmedehabb/wsp-compiler)] ![GitHub stars](https://img.shields.io/github/stars/ahmedehabb/wsp-compiler.svg?logo=github&label=Stars) · 将可读 Python 程序确定性编译为网络权重，无需 SGD 或 LLM 逐项写浮点数；八项 WeightBench 平均报告 0.962，并验证循环计算，前提是算法已知.

- **[Agentic Weight Programming]** `[Safety-Preserving Editing]` `[Agent Adaptation]` Agentic Weight Programming: Gradient-Free Fine-Tuning that Learns New Tasks While Preserving Safety (**arXiv 预印本 2026**) [[论文](https://arxiv.org/abs/2612.44735)] · 根据激活信息由智能体编写的编辑在 11 组模型—任务上显著提升准确率，并满足隐藏安全损害 +2.0 个百分点界限；常规 LoRA 在七组上不满足界限.

- **[Counterfactual Unlearning]** `[Counterfactual Unlearning]` `[Retention]` Forget as if Never Learned: LLM Unlearning by Agentic Weight Programming (**arXiv 预印本 2026**) [[论文](https://arxiv.org/abs/2612.44693)] · 智能体对逐事实反事实目标编写免梯度遗忘编辑；改写问答损失与重训练相关性分别为 0.88（1B）/0.86（3B），训练基线最高 0.68.

- **[When Agents Rewrite Weights]** `[Matched Editors]` `[Behavior Repair]` When Agents Can Rewrite Model Weights (**arXiv 预印本 2026**) [[论文](https://arxiv.org/abs/2612.44245)] · 四个编辑器在 48 组配对会话中可控制已有行为并修复故障，但新增推理能力证据有限；关闭思考模式几乎恢复既有数学编辑的增益.

- **[LAW]** `[LAW]` `[Robot Policies]` Can Large Language Models Directly Construct Neural Robot Policies? (**arXiv 预印本 2026**) [[论文](https://arxiv.org/abs/2612.45610)] · LAW 利用指令和回放直接写入冻结的 ANN/SNN 策略，在 40 项 LIBERO 任务达到 91.60%/94.25%；后续 96.15% 的 ANN 结果含梯度调整.

- **[QwenQPU]** `[Classical Simulation]` `[Compiled Circuit]` QwenQPU: A Large Language Model with an Internal Quantum Processing Unit (**arXiv 预印本 2026**) [[论文](https://arxiv.org/abs/2612.44012)] [[代码](https://github.com/xi-zhao/QwenQPU)] ![GitHub stars](https://img.shields.io/github/stars/xi-zhao/QwenQPU.svg?logo=github&label=Stars) · 免梯度将经典量子电路模拟器编译进四个 Qwen 层：启用后 48/48 正确，禁用时 4/48；外部 Qiskit 同样全部正确且更快，并非量子硬件.

- **[Writing Features]** `[Zero-Shot Vision]` `[Feature Calibration]` Writing Features, Struggling to Classify: Inside Zero-Shot Weight-Space Programming (**arXiv 预印本 2026**) [[论文](https://arxiv.org/abs/2612.41919)] · 无工具、无数据的直接写权重视觉模型落后于监督训练；前层特征虽有作用，却不足以让 LLM 成功校准最终分类头.

- **[LoopedWSP]** `[循环 Transformer]` `[算法构造]` Looped Weight-Space Programming: LLM-Written Transformers for Long Algorithmic Reasoning（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.41432)] [[代码](https://github.com/mbzuai-oryx/LoopedWSP)] ![GitHub stars](https://img.shields.io/github/stars/mbzuai-oryx/LoopedWSP.svg?logo=github&label=Stars) · 将已知算法的单步计算免梯度编译到循环 Transformer；约 20K 权重在 1,000 个 Maze-Hard 测试迷宫中全部成功，而作者报告的训练基线未成功。算法事先已知。

- **[WSP4VLA]** `[VLA Transfer]` `[Retention]` WSP4VLA: Cross-Task Generalization in Weight Space Programming for Vision-Language-Action Models (**arXiv 预印本 2026**) [[论文](https://arxiv.org/abs/2612.41035)] [[代码](https://github.com/DSBA-Lab/WSP4VLA)] ![GitHub stars](https://img.shields.io/github/stars/DSBA-Lab/WSP4VLA.svg?logo=github&label=Stars) · 相机旋转条件下，直接复用数值增量为 58.0%，原模型 59.6%；按任务重运行编辑程序则为 77.7%。共享编辑改善 8 组中的 7 组，但其中 3 组干净任务下降.

- **[Autonomous Detector Discovery]** `[Detector Discovery]` `[Diffusion Models]` An Autonomous Discovery Agent for Detecting Text-to-Image Entity Hallucination in Weight Space (**arXiv 预印本 2026**) [[论文](https://arxiv.org/abs/2612.43164)] · 七个智能体在三个文生图模型中发现 229 个免训练检测器；使用 200 个有标注实体选择后，冻结检测器在人工评测基准上平均 AUROC 为 0.832.

- **[WSP Unlearning Strength]** `[Unlearning]` `[Edit Strength]` Which Weights Should Change, and by How Much? Machine Unlearning with Language Agents (**arXiv 预印本 2026**) [[论文](https://arxiv.org/abs/2612.37502)] · 智能体定位 MNIST 人工关联后，完全移除的编辑 46/47 更接近重训练，部分移除仅 14/47；定位正确不代表编辑强度校准正确.

- **[WSP Knowledge Editing]** `[Knowledge Editing]` `[Agent Strategies]` Weight-Space Programming as Knowledge Editing: An Exploratory Study of Agent Strategies (**arXiv 预印本 2026**) [[论文](https://arxiv.org/abs/2612.36214)] [[代码](https://github.com/aip-hd-research/wsp_for_ke)] ![GitHub stars](https://img.shields.io/github/stars/aip-hd-research/wsp_for_ke.svg?logo=github&label=Stars) · 在 Pythia-14M/GPT-2 XL 上，智能体大多复用已有知识编辑技术而非从权重推导机制；较新颖的编辑构造仅部分可迁移.

- **[WEAVER]** `[Security Evaluation]` `[Defense Audit]` Defeating the Backdoor-Defense Playbook: Can an LLM Weave an Unremovable Weight-Space Backdoor? (**arXiv 预印本 2026**) [[论文](https://arxiv.org/abs/2612.37432)] · 从安全评估角度研究权重编辑与事后防御；具备防御感知的编辑可能挑战传统去除方法，权重审计智能体可去除其中部分案例；不代表一般新任务学习能力.

- **[What Do LLM-Written Weights Add?]** `[实用价值]` `[直接程序基线]` What Do LLM-Written Weights Add?（**OpenReview 预印本 2026（TMLR 审稿中）**）[[论文](https://openreview.net/forum?id=YSli0EYx9X)]

- **[Label Bias over Visual Evidence]** `[视觉语言]` `[与微调对比]` Label bias over visual evidence: LoRA, full fine-tuning and weight-space programming of a vision-language model for apparel technique attributes（**OpenReview 预印本 2026（TMLR 审稿中）**）[[论文](https://openreview.net/forum?id=ulQTu6Vac0)]

- **[WSP on Biological Sequence Models]** `[权重读取]` `[负面结果]` Weight-Space Programming Diagnoses Hidden Shortcuts in Biological Sequence Models but Neither Rescues Pretrained Generalization nor Compiles Complex Recognition（**bioRxiv 预印本 2026**）[[论文](https://doi.org/10.64898/2026.12.10.772379)]

- **[WSP in Accounting]** `[领域迁移]` `[负面结果]` Weight-Space Programming in Accounting（**SSRN 预印本 2026**）[[论文](https://doi.org/10.2139/ssrn.7753408)]

- **[R^3]** `[递归自编辑]` `[编辑器选择]` R^3 = RSI Freedom? One Model, Three Roles, and the Ability to Improve the Improver（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.35479)]

- **[Thunderstorm Nowcasting WSP]** `[雷暴临近预报]` `[重校准基线]` Can LLM Agents Add Forecast Skill by Editing Network Weights? Lessons from a Thunderstorm-Nowcasting Experiment（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.35333)]

- **[WISP]** `[灵巧手操作]` `[从零编写策略]` WISP: Dexterous Manipulation Policies from Scratch via Weight Space Programming（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.29333)]

- **[Post-Cutoff Tabular WSP]** `[截止日后数据]` `[记忆性对照]` Knowledge or Memorisation? Weight-Space Programming on Post-Cutoff Tabular Data（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.26234)] [[代码](https://github.com/lusob/wsp-automl)] ![GitHub stars](https://img.shields.io/github/stars/lusob/wsp-automl.svg?logo=github&label=Stars)

- **[WSP for Autonomous Driving]** `[闭环驾驶]` `[编辑迁移]` Weight-Space Programming for Autonomous Driving: From Benchmarks to a Real Car（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.19363)]

- **[Extinguishing the Sparks]** `[反事实对照]` `[能力边界]` Extinguishing the Sparks of Weight-Space Programming: What Frontier LLMs Actually Do When They Read and Edit Neural Network Weights（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.07194)]

- **[Cell2Sentence WSP]** `[单细胞模型]` `[简单基线对照]` Initial Controlled Studies of Weight Space Programming in Biological Foundation Models（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.02470)] [[代码](https://github.com/daanishaqureshi/weight-space-biology)] ![GitHub stars](https://img.shields.io/github/stars/daanishaqureshi/weight-space-biology.svg?logo=github&label=Stars)

- **[WSP versus GRPO]** `[与 GRPO 对照]` `[格式修复]` Can Weight-Space Programming Replace GRPO for LLM Post-Training?（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.25872)]

- **[CCF]** `[微调漂移]` `[从智能体到算法]` From Weight-Space Surgery to Contrastive Filtering: Post-Hoc Repair of LoRA Fine-Tuning Drift（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.31817)]

- **[Beyond Loop Escape]** `[机制审计]` `[强制终止对照]` Beyond Loop Escape: Recurrent Horizon Truncation and the Limits of Feature Hijacking in LLM Weight-Space Editing（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.19633)] [[代码](https://github.com/skethz/beyond-loop-escape)] ![GitHub stars](https://img.shields.io/github/stars/skethz/beyond-loop-escape.svg?logo=github&label=Stars)

- **[When the Model Holds the Scalpel]** `[安全篡改]` `[权重锁定]` When the Model Holds the Scalpel: Breaking and Locking LLM Alignment in Weight Space（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.35476)]

- **[ModelRx]** `[发布门控]` `[静默神经元修复]` ModelRx: A Structured and Auditable Weight-Space Programming Framework for LLM Repair（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.32829)]

- **[Weight-Space Model Pruning]** `[结构化剪枝]` `[封存测试]` Weight-Space Model Pruning（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.32566)]

- **[ASPIRE (G-Schur)]** `[通道腾空复用]` `[条件规则]` ASPIRE: A Weight-Space Programming System via Generalized Schur-Complement Absorption（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.29914)] [[项目主页](https://nju3dv-humanoidgroup.github.io/ASPIRE/)]

- **[Don't Train It, Write It]** `[新能力写入]` `[精确算术]` Don't Train It, Write It: An AI Agent Writes New Capabilities into Language Model Weights（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2611.28483)]

- **[Hide and Restore Facts]** `[遗忘审计]` `[盲审智能体]` Coding Agents Can Hide and Restore Facts in Model Weights（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.15395)]

- **[Altum]** `[循环 Transformer]` `[犹豫修复]` Language Models Can Manufacture and Scale Looped Transformers via Weight Rewriting（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2611.38273)]

- **[Keel]** `[视觉语言模型]` `[思考循环]` Keel: A Frontier Model Teaches a Vision-Language Model by Rewriting Its Weights（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2611.25257)]

- **[Climate Emulator Weight Atlas]** `[气候模拟器]` `[权重图谱]` Language-model agents map and edit the weights of climate emulators（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2611.41428)]

- **[Temporal Weight Surgery]** `[视频定位]` `[故障诊断]` Temporal Weight Surgery: Repairing Video Grounding with LLM Editors（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2611.33339)]

- **[Weight-Page Reviewer]** `[后门审查]` `[权重差分]` Can an LLM Find a Backdoor by Reading a Model's Weights? Reviewing Finetuned Updates from a One-Page Summary of the Weight Change（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2611.35561)]

- **[AstraForge]** `[多任务策略]` `[回合门控修复]` AstraForge: Continual Learning Capability Evolution by Efficient Weight Space Programming（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.21586)]

- **[WSP for Activity Recognition]** `[可穿戴传感器]` `[成本核算]` Beyond Training in Human Activity Recognition: Weight-Space Programming with LLMs（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.29121)] [[代码](https://github.com/IoTUniurb/weight_space_programming)] ![GitHub stars](https://img.shields.io/github/stars/IoTUniurb/weight_space_programming.svg?logo=github&label=Stars)

- **[Open-Weight LLMs as Weight Programmers]** `[开放权重编辑器]` `[读写能力评测]` Tool Use and Reasoning are Key to Weight Space Programming with Open-Weight LLMs（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.27474)]

- **[WSP Initialization for KANs]** `[Kolmogorov-Arnold 网络]` `[编写式初始化]` Initializing Kolmogorov-Arnold Networks by Weight-Space Programming（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.23884)]

- **[ManiCycle]** `[机器人操作]` `[编辑或再训练]` ManiCycle: Closing the Loop on Policy Self-Improvement with Weight Editing（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.30834)] [[项目主页](https://manicycle.github.io/)] [[代码](https://github.com/ManiCycle/manicycle)] ![GitHub stars](https://img.shields.io/github/stars/ManiCycle/manicycle.svg?logo=github&label=Stars)

- **[wsp_toolkit]** `[智能体工具包]` `[WeightBench 评测]` Weight-Space Programming Needs a Standard Library（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.22773)] [[代码](https://github.com/Exorust/wsp-toolkit)] ![GitHub stars](https://img.shields.io/github/stars/Exorust/wsp-toolkit.svg?logo=github&label=Stars)

- **[Programmed HAR Encoders]** `[可复用编码器]` `[标注稀缺]` Weight-Space Programming of Reusable Neural Representations for Human Activity Recognition（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.28354)]

- **[WSRO]** `[多智能体博弈]` `[精确验证]` Weight-Space Response Oracles: Generalizing Program Equilibrium from Code to Neural Weights（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.26840)]

- **[In-Place Estimator Surgery]** `[数据库查询优化]` `[闭式修复]` In-Place Weight-Space Surgery for Learned Cardinality Estimators Under Long-Tail Errors and Data Drift（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.19953)]

- **[From Code to Weights]** `[算法编译]` `[云资源调度]` From Code to Weights: LLM-Assisted Synthesis of Programmable Neural Circuits for Cloud Resource Management（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.25465)] [[代码](https://github.com/MosesSymeonidis/from-code-to-weights)] ![GitHub stars](https://img.shields.io/github/stars/MosesSymeonidis/from-code-to-weights.svg?logo=github&label=Stars)

- **[Symbolic Features from Weights]** `[符号特征还原]` `[科学模型]` LLMs can discover symbolic features by looking at the weights of trained neural networks（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.24624)]

- **[C2 Rewiring Control]** `[读取对照]` `[捷径检验]` When Can a Rewiring Control Test LLM Weight Readers? C2 and an Eligibility Protocol（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2611.29120)]

- **[LLM Inference as a Learning Rule]** `[LLM 作优化器]` `[仅标量损失]` LLM Inference as a Learning Rule: Neural Weight Adaptation from Scalar Feedback（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.22787)] [[代码](https://github.com/dishierweidu/llm-inference-as-a-learning-rule)] ![GitHub stars](https://img.shields.io/github/stars/dishierweidu/llm-inference-as-a-learning-rule.svg?logo=github&label=Stars)

- **[WorldEdit]** `[世界模型校验]` `[足式机器人]` WorldEdit: Agents Edit the Weights, a Differentiable World Model Checks and Refines Them（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.21440)]

- **[MSP-Bench]** `[架构与权重编辑]` `[拒答]` MSP: From Weight-Space Programming to Model-Space Programming for Zero-Gradient Repair of Foundation Models（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.20369)] [[项目主页](https://dengzhe-hou.github.io/Model-Space-Programming/)] [[代码](https://github.com/dengzhe-hou/Model-Space-Programming)] ![GitHub stars](https://img.shields.io/github/stars/dengzhe-hou/Model-Space-Programming.svg?logo=github&label=Stars)

- **[Unseen Token Editing]** `[未见词元]` `[封存测试]` Representing Unseen Tokens by Direct Weight Editing: An LLM-Agent Study on Security-Patch Classifiers（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.17823)]

- **[Sim-to-Real Policy Repair]** `[仿真到现实]` `[匹配轨迹预算]` Sim-to-Real Policy Repair using Weight-Space Programming（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.17806)]

- **[ALTER]** `[VLA 持续学习]` `[LoRA 能力保持]` Learn, Then Edit: LLM-Agent Weight-Space Programming for Continual VLA Learning（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.16706)] [[代码](https://github.com/lzrbit/ALTER)] ![GitHub stars](https://img.shields.io/github/stars/lzrbit/ALTER.svg?logo=github&label=Stars)

- **[UnWSP]** `[扩散模型遗忘]` `[行为反馈]` UnWSP: Discovering Concept Unlearning Interventions through Weight-Space Programming（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.16657)]

- **[DriveSurgeon]** `[驾驶策略]` `[能力保持检查]` DriveSurgeon: LLM Agents Repair Autonomous Driving Policies by Weight Space Editing（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.16385)] [[代码](https://github.com/lzrbit/DriveSurgeon)] ![GitHub stars](https://img.shields.io/github/stars/lzrbit/DriveSurgeon.svg?logo=github&label=Stars)

- **[WSP Misalignment Audit]** `[安全审计]` `[非目标影响]` Can Weight-Space Programming Misalign LLMs?（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.15908)]

- **[From Diagnosis to Repair]** `[参数故障]` `[微调对照]` From Diagnosis to Repair: An Empirical Study of Weight-Space Programming（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.14947)] [[代码](https://github.com/FabSchmeiss/FromDiagnosisToRepair)] ![GitHub stars](https://img.shields.io/github/stars/FabSchmeiss/FromDiagnosisToRepair.svg?logo=github&label=Stars)

- **[EDIT]** `[部署后运动控制]` `[在线修复]` Large Language Models Can Edit Robot Policies in Weight Space（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.14417)]

- **[Vision Weight-Space Reasoning]** `[权重统计]` `[网络生成]` Weight Space Reasoning: Reading and Writing Weights of Computer Vision Models（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.13259)]

- **[AgentMimic]** `[跨本体迁移]` `[仿真反馈]` AgentMimic: Cross-Embodiment Transfer for Humanoid Whole-Body Control with Agentic Weight Editing（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.12289)] [[项目](https://agentmimic.github.io/)]

- **[NeuralOS]** `[权重程序卸载]` `[确定性重放]` NeuralOS: Exact Removal of Weight Programs by Deterministic Replay（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.11933)]

- **[AWE-bench]** `[重复试验]` `[能力保持门槛]` AWE-bench: Evaluating How Reliably LLM Agents Edit Language Model Weights（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.06726)] [[代码](https://github.com/chi2liu/awe-bench)] ![GitHub stars](https://img.shields.io/github/stars/chi2liu/awe-bench.svg?logo=github&label=Stars)

- **[Weights2Fix]** `[分割网络修复]` `[匹配随机搜索]` Weights2Fix: Training-free maintenance of infrastructure segmentation networks by an LLM agent that edits their weights（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.05434)] [[代码](https://github.com/aishaajmal-sydney/weights2fix)] ![GitHub stars](https://img.shields.io/github/stars/aishaajmal-sydney/weights2fix.svg?logo=github&label=Stars)

- **[Spec2Weights]** `[Float32 形式化认证]` `[程序到权重]` Spec2Weights: Certifying Networks that a Language Model Writes from a Specification（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2611.34711)]

- **[Patient World Model Repair]** `[已知真值评估]` `[非目标影响]` Can AI Agents Repair Patient World Models?（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.13763)] [[代码](https://github.com/Yangxinyee/patient-wm-agent-repair)] ![GitHub stars](https://img.shields.io/github/stars/Yangxinyee/patient-wm-agent-repair.svg?logo=github&label=Stars)

- **[BioWSP]** `[生物医学基准]` `[无训练样本构造]` BioWSP: LLM Agents are Strong Weight-space Programmers for Diverse Biomedical ML Tasks（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.10537)]

- **[Patch, Don't Retrain]** `[机器人策略]` `[Git 式补丁]` Patch, Don't Retrain: Can LLM Agents Program the Weights of a Complex Robot Policy?（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.10458)]

- **[WSP-Weather]** `[AI 气象模型]` `[长时滚动修复]` Physics-guided mechanistic weight editing: Resolving dynamical mismatches in AI weather models with LLMs（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.11187)] [[代码](https://github.com/AGI-2030/WSP-Weather)] ![GitHub stars](https://img.shields.io/github/stars/AGI-2030/WSP-Weather.svg?logo=github&label=Stars)

- **[LLM-Written CXR Weights]** `[胸部 X 光]` `[匹配基线]` Can an LLM Write a Medical Classifier's Weights? A Controlled Test of Weight-Space Programming on Pediatric Chest X-rays（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.08165)] [[代码](https://github.com/mahdhindi/llm-written-cxr-weights)] ![GitHub stars](https://img.shields.io/github/stars/mahdhindi/llm-written-cxr-weights.svg?logo=github&label=Stars)

- **[RV-WSP]** `[视觉语言十类识别]` `[监督岭回归拟合]` RV-WSP: Forward-Only Weight Editing for Ten-Class Visual Recognition（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.07010)]

- **[Inference-Configuration Check]** `[预注册复现]` `[关闭思考基线]` How Much of a Weight-Space Edit's Gain Does an Inference Configuration Recover? A Preregistered Check on Qwen3.5-0.8B（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.05890)] [[预注册](https://osf.io/w4g7u)] [[数据](https://osf.io/3r9vq)]

- **[Autonomous Safety Control]** `[安全对齐]` `[削弱与恢复]` Can LLM Agents Program Model Safety? Exploring Autonomous Safety Control in Weight Space（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.05484)]

- **[Bench-DoReMi]** `[故障披露]` `[信息缺失]` Bench-DoReMi: Can LLMs Repair Domain Models with Missing Information?（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.04093)] [[代码](https://github.com/HeartyHaven/Bench-DoReMi)] ![GitHub stars](https://img.shields.io/github/stars/HeartyHaven/Bench-DoReMi.svg?logo=github&label=Stars)

- **[PolicyPolish]** `[光网络强化学习]` `[策略修复]` PolicyPolish: LLM-Guided Weight Editing of Reinforcement Learning Policies for Dynamic RMSA in Elastic Optical Networks（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.02938)]

- **[CoreTab]** `[表格分类]` `[稀疏规则网络]` Neural Engineering with Weight-Space Programming: Efficient Tabular Predictors Built by LLMs（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.01168)] [[代码](https://github.com/CORE-COgnitive-softwaRE-Labs/corewsp)] ![GitHub stars](https://img.shields.io/github/stars/CORE-COgnitive-softwaRE-Labs/corewsp.svg?logo=github&label=Stars)

- **[Edits Without Abilities]** `[视觉语言文档 OCR]` `[代理指标优化]` Edits Without Abilities: Weight-Space Programming on a Small Vision-Language Model（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2611.39858)] [[代码](https://github.com/misraj-ai/wsp-vlm)] ![GitHub stars](https://img.shields.io/github/stars/misraj-ai/wsp-vlm.svg?logo=github&label=Stars)

- **[Bench the Weights]** `[注入缺陷]` `[轨迹分析]` Bench the Weights: Can AI Agents Debug Neural Networks?（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2611.37936)] [[代码](https://github.com/Rhine-AI-Lab/BenchTheWeights)] ![GitHub stars](https://img.shields.io/github/stars/Rhine-AI-Lab/BenchTheWeights.svg?logo=github&label=Stars)

- **[WEBench]** `[难度阶梯]` `[构造与学习权重对比]` Generalization, Explainability and Limitation of Weight-Space Programming（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2611.37841)] [[代码](https://github.com/StanfordBioinformatics/WEBench)] ![GitHub stars](https://img.shields.io/github/stars/StanfordBioinformatics/WEBench.svg?logo=github&label=Stars)

- **[Steering Out of the Loop]** `[可达范围外检验]` `[推理循环]` Steering Out of the Loop: Does Weight-Space Programming Add Reasoning Ability?（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2611.38097)] [[代码](https://github.com/Yangxinyee/steering-out-of-the-loop)] ![GitHub stars](https://img.shields.io/github/stars/Yangxinyee/steering-out-of-the-loop.svg?logo=github&label=Stars)

- **[OpenWSP]** `[基准评测]` `[读取/编辑/技能任务]` How Much Weight Can Your LLM Bench? Benchmarking Weight-Space Programming on Open Language Models（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2611.36676)] [[代码](https://github.com/MoreiraP12/OpenWSP)] ![GitHub stars](https://img.shields.io/github/stars/MoreiraP12/OpenWSP.svg?logo=github&label=Stars) [[项目](https://moreirap12.github.io/OpenWSP/)]

- **[WeightRec]** `[流式推荐更新]` `[时间前向验证]` WeightRec: Evolving Sequential Recommenders with LLM-Guided Weight Edits（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2611.36398)]

- **[AME]** `[少样本视觉语言适应]` `[智能体设计程序]` Few-Shot Adaptation of Vision-Language Models via Agentic Model Editing（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2611.34036)]

- **[Scalpel and Brush]** `[剪枝]` `[指标审计]` Scalpel and Brush: Pruning and Targeted Weight Editing of a Small Language Model by a Single LLM Agent（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2611.33426)]

- **[Game-Theoretic Weight Reading]** `[精确评估]` `[读取/构造/修复]` Reading, Writing and Repairing Game-Theoretic Policies in Weight Space（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2611.31979)]

- **[Weight-Space Programming of JEPA World Models]** `[世界模型]` `[全文实证待核对]` Weight-Space Programming of JEPA World Models（**alphaXiv 手稿 2026**）[[论文](https://www.alphaxiv.org/abs/2611.wsp-jepa)] [[代码](https://github.com/suayptalha/wsr)] ![GitHub stars](https://img.shields.io/github/stars/suayptalha/wsr.svg?logo=github&label=Stars)

- **[Weight Coding]** `[生产推荐系统]` `[在线 A/B 评估]` Weight Coding: Evolving Web-Scale Recommenders through Direct Weight Edits with LLM Agents（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2611.29613)]

- **[Blind Deployment-Fault Repair]** `[盲诊断]` `[脚本对照]` Where Does Weight-Space Programming Help in Repairing Vision Models?（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2611.28781)]

- **[LLM-Guided Transformer Repair]** `[控制器与算子区分]` `[匹配搜索]` Can an LLM Repair a Language Model in Weight Space Without Gradient Training?（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2611.25613)]

- **[VLM Repair Low-Bit Audit]** `[数值取证]` `[舍入对照]` Weight Space Programming for Vision Language Model Repair（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2611.23615)]

- **[Materials-Science WSP]** `[无标签构造]` `[科学先验]` Weight-Space Programming for Materials Science（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2611.22013)] [[代码](https://github.com/sheikhahnaf/weightspace-programming-for-material-science)] ![GitHub stars](https://img.shields.io/github/stars/sheikhahnaf/weightspace-programming-for-material-science.svg?logo=github&label=Stars)

- **[Diffusion Program Construction]** `[程序与修订区分]` `[优化器参与]` What Does Weight-Space Programming Add to Diffusion Editing? Program Construction versus Score-Guided Refinement（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2611.22228)]

- **[Weight-Space Reading]** `[行为预测]` `[无效编辑对照]` Weight-Space Reading（**alphaXiv 手稿 2026**）[[论文](https://www.alphaxiv.org/abs/2611.weight-space-reading-language-models)] [[代码](https://github.com/suayptalha/wsr)] ![GitHub stars](https://img.shields.io/github/stars/suayptalha/wsr.svg?logo=github&label=Stars)

- **[FWSP]** `[确定性编辑]` `[能力边界]` Do We Really Need an LLM for Weight-Space Programming? A Unified Forward-Only Optimization Framework and Its Capability Boundaries（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2611.34612)]

- **[Kolpona]** `[RTL 生成]` `[神经元编程]` Kolpona: An Agentic Framework with Gradient-Free Neuron Programming for RTL Generation（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.33973)]

- **[Closed-Form Classifiers]** `[冻结编码器]` `[监督闭式分类头]` Fine-Tuning Without Gradients? Closed-Form, LLM-Written Classifiers on a Frozen Encoder（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.33972)]

- **[Tool-Free Quantization Repair]** `[量化修复]` `[无工具权重读取]` Can a Frontier LLM Repair a Quantized Network by Tool-Free Weight-Space Programming?（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.33031)] [[代码](https://github.com/urbste/weight-space-programming-ptq)] ![GitHub stars](https://img.shields.io/github/stars/urbste/weight-space-programming-ptq.svg?logo=github&label=Stars)

- **[Robot Foundation Model Repair]** `[机器人基础模型]` `[执行故障修复]` Weight-Space Programming for Targeted Repair of Robot Foundation Models（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.31715)]

- **[TowerBridge]** `[跨检查点规则]` `[多模态检索]` TowerBridge: Bridging the Dual-Encoder Modality Gap via Weight-Space Programming（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.31233)]

- **[Self-Upgrading Embodied Agents]** `[模型自编辑]` `[文本具身环境]` Self-Upgrading Embodied Agents（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.31117)]

- **[IR-ODWSP]** `[目标检测]` `[逆重参数化]` Reparameterizing Your Object Detectors for Weight Space Programming（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.29882)] [[代码](https://github.com/WongKinYiu/ODWSP)] ![GitHub stars](https://img.shields.io/github/stars/WongKinYiu/ODWSP.svg?logo=github&label=Stars)

- **[SELFWRITE]** `[递归自编辑]` `[隐藏验收集]` Recursive Self-Editing: LLMs Program Their Own Weight Edits for Self-Improvement（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.29513)]

- **[PAWP-TTS]** `[语音合成]` `[负面证据]` PAWP-TTS: Phoneme-Aware Weight Programming for Compact Bilingual English-Nepali Speech Synthesis（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.29455)] [[代码](https://github.com/Firojpaudel/PAWP_TTS)] ![GitHub stars](https://img.shields.io/github/stars/Firojpaudel/PAWP_TTS.svg?logo=github&label=Stars)

- **[Self-WSP]** `[模型自编辑]` `[随机搜索对照]` Self-WSP: Can Language Models Improve Themselves Through Weight-Space Programming?（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.28833)]

- **[Autonomous Parameter Surgery]** `[安全评估]` `[选择性权重篡改]` Autonomous Parameter Surgery: How LLMs Implant Selective Backdoors into Language Models（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.27920)]

- **[TrojanMaxxing]** `[安全评估]` `[视觉语言模型]` TrojanMaxxing: One-shotting VLM Backdoors with Weight-Space Programming（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.27425)]

- **[Spatial WSP vs LoRA]** `[同骨干对照]` `[能力保持权衡]` Writing Weights or Training Them? Spatial Reasoning through Weight-Space Programming and Low-Rank Adaptation（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.27089)]

- **[Particle-Physics WSP]** `[科学模型修复]` `[机制对照]` Weight-space programming and mechanistic interpretability for model editing in particle physics（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.27079)] [[代码](https://github.com/rbonnetguerrini/WSP-mech-interp-for-model-editing-in-particle-physics)] ![GitHub stars](https://img.shields.io/github/stars/rbonnetguerrini/WSP-mech-interp-for-model-editing-in-particle-physics.svg?logo=github&label=Stars)

- **[ICL-to-Weights]** `[上下文内化]` `[知识匹配对照]` Weight-Space Programming Writes In-Context Learning and Matches Fine-Tuning in Language Models（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.26841)] [[代码](https://github.com/y3nk0/weight-space-programming-study)] ![GitHub stars](https://img.shields.io/github/stars/y3nk0/weight-space-programming-study.svg?logo=github&label=Stars)

- **[Edit-Ready Vision Training]** `[可编辑性训练]` `[梯度训练骨干]` Training Vision Models for LLM-Driven Weight-Space Programming（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.26408)]

- **[Self-Rewriting]** `[模型自修改]` `[持续改进]` Language Models Can Rewrite Their Own Weights（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.21885)] [[项目](https://www.jiajunfan.com/projects/self-rewriting/)]

- **[WeightCode]** `[能力植入]` `[程序复用]` WeightCode: Installing New Capabilities into Neural Networks via Weight-Space Programming（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.25476)] [[代码](https://github.com/Gen-Verse/Weight-Intelligence)] ![GitHub stars](https://img.shields.io/github/stars/Gen-Verse/Weight-Intelligence.svg?logo=github&label=Stars)

- **[WSP Beyond Transformers]** `[架构设计]` `[稀疏联想记忆]` Weight-Space Programming Doesn't Need Transformers（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.22055)] [[代码](https://github.com/effl-lab/Weight-Space-Programming)] ![GitHub stars](https://img.shields.io/github/stars/effl-lab/Weight-Space-Programming.svg?logo=github&label=Stars)

- **[Tractor Guidance WSP]** `[真实控制]` `[权重构造]` Weight-space programming for tractor guidance controller: large language models natively write neural network weights that steer a real tractor（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.21958)]

- **[Same Fix, Different Weights]** `[复现]` `[修复机制]` Same Fix, Different Weights: Replicating Weight-Space Programming with Claude（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.20953)] [[代码](https://github.com/Cenrax/weight-space-programming-claude)] ![GitHub stars](https://img.shields.io/github/stars/Cenrax/weight-space-programming-claude.svg?logo=github&label=Stars)

- **[Weights & Caches]** `[表格基础模型]` `[权重与缓存]` Weights & Caches: LLMs Can Program Tabular Foundation Models（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.20174)]

- **[Zero-Shot Structured-Data WSP]** `[零样本构造]` `[结构化数据]` Zero-Shot Weight-Space Programming for Prediction and Classification of Target Variables in Structured Datasets（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.19292)]

- **[WeightBench]** `[基准评测]` `[42 项任务]` WeightBench: Evaluating Language Models as Weight-Space Programmers（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.18553)] [[代码](https://github.com/Aayush-Marasini/WeightBench)] ![GitHub stars](https://img.shields.io/github/stars/Aayush-Marasini/WeightBench.svg?logo=github&label=Stars)

- **[Computational-Biology Python WSP]** `[计算生物学]` `[行为修复]` Weight-Space Programming Changes How an LLM Uses Python for Computational Biology（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.20566)] [[仓库；代码待发布](https://github.com/satouma7/bioWSP)] ![GitHub stars](https://img.shields.io/github/stars/satouma7/bioWSP.svg?logo=github&label=Stars)

- **[YOLO26 Weight Editing Study]** `[目标检测]` `[负面证据]` Can Large Language Models Optimize Pretrained Neural Network Weights? A Multi-Phase Empirical Evaluation of Gradient-Free Editing in YOLO26 Object Detection（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.17789)]

- **[Just Sort It!]** `[机制检验]` `[解析编辑]` Just sort it! A note on the LP behind rank-one anti-loop edits（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.21432)]

- **[SGNE-CC v2]** `[球面旋转]` `[稀疏防循环编辑]` SGNE-CC v2: Training-Free Spherical Rotation of 205 `down_proj` Columns (0.0177%) in DeepSeek-R1-Distill-Qwen-1.5B（**Zenodo 2026**）[[预印本](https://doi.org/10.5281/zenodo.24398165)] [[代码](https://github.com/Nondual-Observer/deepseek-r1-1.5b-sgne-cc-v2)] [[权重](https://huggingface.co/Nondual-Observer/DeepSeek-R1-Distill-Qwen-1.5B-SGNE-CC-v2)] ![GitHub stars](https://img.shields.io/github/stars/Nondual-Observer/deepseek-r1-1.5b-sgne-cc-v2.svg?logo=github&label=Stars)

- **[SGNE-CC]** `[机制审计]` `[保范数编辑]` Weight-Space Audit of MIT-p50c and DNA Weight Editing (SGNE-CC) on Qwen3.5-0.8B at a 32,768-Token Generation Limit（**Zenodo 2026**）[[预印本](https://doi.org/10.5281/zenodo.24235218)] [[代码](https://github.com/Nondual-Observer/dna-weight-editing)] [[权重](https://huggingface.co/Nondual-Observer/Qwen3.5-0.8B-SGNE-CC)] ![GitHub stars](https://img.shields.io/github/stars/Nondual-Observer/dna-weight-editing.svg?logo=github&label=Stars)

- **[WSP Backdoor Security Study]** `[安全审计]` `[权重编辑]` Can LLMs Write Backdoors? An Empirical Security Study of Weight-Space Programming（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.17395)]

- **[Computation, Not Weight Access]** `[审计对照]` `[黑箱比较]` Computation, not weight access: large language models as auditors of clinical prediction networks（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.07847)] [[代码](https://github.com/Chth1z/llm-clinical-network-audit)] ![GitHub stars](https://img.shields.io/github/stars/Chth1z/llm-clinical-network-audit.svg?logo=github&label=Stars)

- **[iWSP]** `[可解释构造]` `[神经科学]` Interpretable Weight-Space Programming Builds Transparent Transformers and Brain Encoding Models（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.18114)] [[代码](https://github.com/csinva/weight-space-programming-autoresearch)] [[报告](https://csinva.io/weight-space-programming-autoresearch/analyze)] ![GitHub stars](https://img.shields.io/github/stars/csinva/weight-space-programming-autoresearch.svg?logo=github&label=Stars)

- **[Replicating and Extending WSP]** `[复现研究]` `[权重读取]` Replicating and Extending Weight-Space Programming: Frontier LLMs Compile Programs into Weights and Read Input Layers（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.21449)]

- **[Rule-to-Network Compilation]** `[规则编译]` `[程序基线]` Compiling Known Rules into Compact Neural Agents: Weight-Space Programming on Unseen Games（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.16981)] [[代码](https://github.com/JensLehmann/weight-space-programming-games)] ![GitHub stars](https://img.shields.io/github/stars/JensLehmann/weight-space-programming-games.svg?logo=github&label=Stars)

- **[Mixed Signals]** `[生物信号]` `[模型构建]` Mixed Signals: Weight-Space Programming for EEG and ECG（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.13758)] [[项目仓库](https://github.com/DaraVaram/BioWSP)] ![GitHub stars](https://img.shields.io/github/stars/DaraVaram/BioWSP.svg?logo=github&label=Stars) [[项目](https://daravaram.github.io/BioWSP/)]

- **[NCP]** `[验证]` `[控制]` NCP: Verifier-Guided Optimization of Weight-Space Control Policies（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.13236)] [[代码](https://github.com/eax/w-isa/tree/main/NCP)] ![GitHub stars](https://img.shields.io/github/stars/eax/w-isa.svg?logo=github&label=Stars)

- **[W-ISA]** `[运行时]` `[事务式编辑]` W-ISA: Transactional Execution of Weight-Space Intervention Programs（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.13232)] [[代码](https://github.com/eax/w-isa)] ![GitHub stars](https://img.shields.io/github/stars/eax/w-isa.svg?logo=github&label=Stars)

- **[Physics2Weight]** `[科学智能]` `[PDE 求解]` Physics2Weight: Direct Neural Network Architecture and Weight Generation from Physical Laws Using Large Language Models（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.12954)]

- **[WSP for Medical Imaging]** `[医学影像]` `[模型构建]` Weight-Space Programming for Medical Imaging: Do We Still Need Training Data?（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.12066)] [[代码](https://github.com/MaximilianLindholz/weight-space-programming-medical)] ![GitHub stars](https://img.shields.io/github/stars/MaximilianLindholz/weight-space-programming-medical.svg?logo=github&label=Stars)

- **[WSP for Policies]** `[策略合成]` `[形式化验证]` Weight-Space Programming of Policies and Their Verification via Model Checking（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.11604)] [[代码](https://github.com/LAVA-LAB/COOL-MC/tree/wsp_verified)] ![GitHub stars](https://img.shields.io/github/stars/LAVA-LAB/COOL-MC.svg?logo=github&label=Stars)

- **[WSP for Quantum Circuits]** `[量子计算]` `[参数合成]` Weight-Space Programming of Variational Quantum Circuits: Large Language Models Write Quantum Circuit Parameters Without an Optimizer（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.11537)] [[代码](https://github.com/DebarshiKunduPSU/Quantum-Weight-Space-Programming)] ![GitHub stars](https://img.shields.io/github/stars/DebarshiKunduPSU/Quantum-Weight-Space-Programming.svg?logo=github&label=Stars)

- **[WSP for Mathematical Optimization]** `[运筹优化]` `[打分网络]` Can a Language Model Write the Weights? An Empirical Study of LLM-Written Scoring Networks for Column Generation and MILP Branching, with a Bus-Driver Scheduling Application（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.09559)] [[代码](https://github.com/butkeraites/llm-written-weights-or)] ![GitHub stars](https://img.shields.io/github/stars/butkeraites/llm-written-weights-or.svg?logo=github&label=Stars)

- **[WSP-Scope]** `[基准评测]` `[LLM 编辑]` Exploring Weight-Space Programming: Capabilities, Generalization, and Limitations（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.09382)] [[代码](https://github.com/WSP-Scope/WSP-Scope-Project)] ![GitHub stars](https://img.shields.io/github/stars/WSP-Scope/WSP-Scope-Project.svg?logo=github&label=Stars) [[项目](https://wsp-scope.github.io/)]

- **[Zero-Shot Game WSP]** `[博弈游戏]` `[策略合成]` Zero-Shot Weight-Space Programming Across a Difficulty-Graded Ladder of Two-Player Games（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.09271)]

- **[Can an LLM Actually Reason about Weights?]** `[权重读取]` `[可靠性]` Can an LLM Actually Reason and Program about Neural Network's Weights or is it just memorization on steroids? Exploring "Weight-Space Programming"（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.08070)]

- **[IWIBench]** `[基准评测]` `[权重内注入]` IWIBench: Evaluating Gradient-Free Model Driven Intra-weight Injection（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.08647)] [[代码](https://github.com/hcltech-robotics/iwibench)] ![GitHub stars](https://img.shields.io/github/stars/hcltech-robotics/iwibench.svg?logo=github&label=Stars)

- **[WeightLoop]** `[实验反馈]` `[持续适应]` WeightLoop: Weight-Space Programming with Experimental Feedback（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.07319)] [[代码](https://github.com/limengran98/WeightLoop)] ![GitHub stars](https://img.shields.io/github/stars/limengran98/WeightLoop.svg?logo=github&label=Stars)

- **[Orbit Audits]** `[权重读取]` `[对称性]` Function-Preserving Audits of Visual Weight Readers（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2611.05798)]

- **[Clinical Network Audits]** `[临床 AI]` `[审计与修复]` Weight-space programming for auditing clinical decision networks（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.05341)] [[代码](https://github.com/hnusrat1/weightspace-rt)] ![GitHub stars](https://img.shields.io/github/stars/hnusrat1/weightspace-rt.svg?logo=github&label=Stars)

- **[Robot Policy Debugging]** `[机器人基础模型]` `[词汇修复]` Can LLMs Debug Robots by Editing Their Weights?（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.09376)]

- **[Instruction Distillation]** `[机器人策略]` `[闭式编辑]` Distilling Instructions into Weights: Closed-Form Edits Fix a Robot Policy's Misreading（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.11894)] [[代码](https://github.com/adeeb10abbas/weightsmith)] ![GitHub stars](https://img.shields.io/github/stars/adeeb10abbas/weightsmith.svg?logo=github&label=Stars)
<!-- AUTO:END direct -->

<a id="weight-space-foundation-models"></a>
### 权重空间基础模型（相关研究）

*相关权重生成研究，不属于 LLM 直接编写权重程序的 WSP。第一方来源为技术博客，尚未经同行评审。*

<!-- AUTO:START foundation-models -->
- **[Theta: A Foundation Model of Neural Networks](https://weightspacelabs.ai/theta/)**（Weight Space Labs 技术博客，2026-12-08；未经同行评审）[[代码](https://github.com/weightspacelabs/theta)] ![GitHub stars](https://img.shields.io/github/stars/weightspacelabs/theta.svg?logo=github&label=Stars) [[模型](https://huggingface.co/weightspacelabs/theta-3B)]。**核心思路：**Theta 是以 5 万个模型权重训练的条件变分权重自编码器（200M/1B/3B），将每 256 个权重编码成 128 维潜变量，用于模型表征、重建、细化及基于梯度的任务优化。 **对未来权重编程的启发：**以功能保持、未见架构及总计算量匹配对照，比较学习型权重先验与智能体编写的编辑程序；尚不能据此认定文本条件生成新能力已经解决。
<!-- AUTO:END foundation-models -->

<a id="reports-and-blogs"></a>
## 📝 报告与博客

<!-- AUTO:START reports -->
- **[AHA!]** `[无 LLM 基线]` `[解析编辑]` Who Needs an LLM to Program an LLM? Introducing AHA!（**技术博客 2026**）[[报告](https://haithamb.github.io/aha/)] [[代码](https://github.com/Eppy-EpHard/AHA)] ![GitHub stars](https://img.shields.io/github/stars/Eppy-EpHard/AHA.svg?logo=github&label=Stars) · 用自动流程取代 LLM 编辑者：由配对重采样得到循环方向，以线性规划求解编辑，再搜索目标层。Qwen3.5-0.8B 的 GSM8K 准确率从 14.0% 升至 71.2%，MATH-500 从 9.8% 升至 51.8%，2B 模型同样受益。作者只主张与智能体的编辑效果相当，并不声称更优；每题仅采样一次、仅用一个随机种子，0.8B 的留出评测沿用了智能体选定的层。

- **[Can a Linear Program Do WSP?]** `[无 LLM 基线]` `[线性规划]` Can a Linear Program Do Weight-Space Programming?（**技术博客 2026**）[[报告](https://nathan.rs/posts/weight-space-lp/)] [[代码](https://github.com/nathanrs/weight-space-lp)] ![GitHub stars](https://img.shields.io/github/stars/nathanrs/weight-space-lp.svg?logo=github&label=Stars) · 表明在循环方向已知时，一个小型线性规划即可重建已发布的 Qwen3.5-0.8B 防循环编辑：改动 16,291 个权重，GSM8K 达 69.6%、MATH-500 达 51.7%，智能体的编辑为 68.2% 与 50.9%。不借助 LLM、由启发式选出的方向可达 65.4% 与 47.8%，随机方向则与原模型相近；被编辑的层仍沿用智能体的选择。

- **[A Closer Look at Sparks]** `[机制检验]` `[激活引导]` A closer look at Sparks of Weight-Space Programming（**技术博客 2026**）[[报告](https://zhi0467.github.io/posts/2026/post6/)] [[代码](https://github.com/Zhi0467/astra-weight-edit-as-steering)] ![GitHub stars](https://img.shields.io/github/stars/Zhi0467/astra-weight-edit-as-steering.svg?logo=github&label=Stars) · 论证已发布的防循环编辑实质上是依赖上下文的激活引导。在 1,152 道测试题上，未编辑的 Qwen3.5-0.8B 有 87.0% 的回答陷入循环，关闭思考后为 4.5%，复现的引导为 29.5%；仅用 32 组对比样本训练的感知向量，循环率明显低于手写版本。准确率的提升与副作用则较小，且结果不一。

- **[Weight-Space Micromachines]** `[植入模块]` `[与强化学习结合]` Weight-Space Micromachines: Brain Implants for LLMs（**技术报告 2026**）[[报告](https://papail.io/papers/wsm/)] [[代码](https://github.com/anadim/weight-space-micromachines)] ![GitHub stars](https://img.shields.io/github/stars/anadim/weight-space-micromachines.svg?logo=github&label=Stars) · Claude Code 为冻结的 Qwen3-0.6B-Base 编写外挂小模块，模块不触发时原模型输出逐比特不变；四至五位数乘法从约 0 提升到 100%，九个植入模块使 BBH 从 41% 升至 55%。在植入基础上再做强化学习优于单独强化学习（GSM8K 80% 对 68%，六个随机种子）。作者指出，多数增益出现在调用工具同样有效的任务上，并披露早期有一轮曾针对测试集调整。

- **[Hand-written Edits on a Model That Cannot Stop Thinking]** `[独立复现]` `[关闭思考基线]` Hand-written weight edits on a model that cannot stop thinking（**Zenodo 报告 2026**）[[报告](https://doi.org/10.5281/zenodo.25075427)] [[代码](https://github.com/Ambar-13/weight-space-cannot-stop)] ![GitHub stars](https://img.shields.io/github/stars/Ambar-13/weight-space-cannot-stop.svg?logo=github&label=Stars) · 在加入仅改解码方式的对照后，重复了 Qwen3.5-0.8B 的防循环编辑。编辑使 MATH-500 从 8.4% 升至 51.2%，但在相同 token 上限下，仅关闭思考即达 50.2%，差异在误差范围内；在 GSM8K、MMLU-Pro 与 IFEval 上，编辑仍领先约 5 至 10 个百分点。不改权重、只在解码时截断循环并强制作答，也可达 48.8%。

- **[WSP with LLMs: A Survey]** `[综述]` `[证据审计]` Weight-Space Programming with Large Language Models: A Survey（**Preprints.org 预印本 2026**）[[报告](https://doi.org/10.20944/preprints202611.2644.v1)] [[代码](https://github.com/bturkoglu/weight-space-programming-survey)] ![GitHub stars](https://img.shields.io/github/stars/bturkoglu/weight-space-programming-survey.svg?logo=github&label=Stars) · 综述了关于 LLM 权重空间编程的首批 70 份报告，并把每条提取的结论对应到原文段落。54 项原始研究中，有 34 项至少在一个任务上被更简单的方法追平，仅 13 项测试过不改权重的修复方式。作者重跑防循环编辑后发现，关闭思考即可用 36% 的 token 取得 94% 的增益。文末给出含 12 个条目的报告清单 WSP-12。

- **[Default-Mode Accuracy Unchanged]** `[批评]` `[默认模式检验]` A published change to a small language model's weights leaves its default-mode math accuracy unchanged（**技术报告 2026**）[[报告](https://mutuo-research.vercel.app/papers/weight-space-programming/v1/)] · 由 AI 撰写、重新检验 Sparks 结论的研究。在默认的非思考模式下，编辑后的 Qwen3.5-0.8B 在 MATH-500 上为 43.0%，未编辑为 43.8%；四项基准合并后的变化为 0.0 ± 1.25 个百分点，仅切换模式就能得到已发布增益的 74–89%。小车策略的修复在全零网络上同样有效，而网络读取往往依据权重的行范数痕迹。

- **[43 Points, 9 Points or None]** `[独立复现]` `[解码条件]` An Agent-Written Weight Edit Raises Qwen3.5-0.8B on MATH-500 by 43 Points Under the Post's Sampler, 9 Under the Model Card's Thinking Preset and 0 or Less With Thinking Off（**Zenodo 报告 2026**）[[报告](https://doi.org/10.5281/zenodo.24626602)] · 按预先固定的方案重跑已发布的防循环编辑，共 500 道 MATH 题，每题采样四次。在原文的采样设置下增益为 43.35 个百分点，在模型卡推荐的思考预设下降至 9.35，关闭思考后为零或略负。若在 1,000 或 2,000 个思考 token 后强制作答，两个模型相差不超过 0.5 个百分点。仅测试一个模型和一个随机种子。

- **[Who Checks the Weight Editors?]** `[对照实验]` `[批评]` Who Checks the Weight Editors? Controls That Change the Reading of LLM-Authored Weight Edits and of Prompt-Rule Effects in Small Language Models（**Zenodo 报告 2026**）[[报告](https://doi.org/10.5281/zenodo.24136374)] · 对 LLM 编写的小模型权重编辑施加七项对照。关闭推理即可用六至九分之一的 token 取回防循环编辑的大部分增益；消融循环方向无法重现增益，对其做反射则可以；不借助智能体找到的循环方向在 60 道题上约能取回 63% 的增益。

- **[Do the Sparks Transfer?]** `[独立复现]` `[跨编辑模型检验]` Do the sparks transfer? Replicating weight-space programming with Claude Opus 5.5（**技术博客 2026**）[[报告](https://sir-olexander.github.io/research/weight-space-programming-claude/)] [[代码](https://github.com/Sir-Olexander/lm_understand-logs-claude)] ![GitHub stars](https://img.shields.io/github/stars/Sir-Olexander/lm_understand-logs-claude.svg?logo=github&label=Stars) · 以 Claude Opus 5.5 重做 Sparks 八项实验中的七项，沿用原始提示词，并先用原始日志校验评测框架。Opus 在读取简单网络和修复小车策略上与 GPT-6 Astra 持平，在无反馈条件下写出的围棋网络更强（胜率 65.6% 对 37.5%），但识别语言模型训练文本仅 12 次中对 6 次，也未随反馈增加而进步。多数条件只运行一次。

- **[When Can a Rank-One Edit Replace RL?]** `[与强化学习对比]` `[预注册]` When Can a Rank-One Weight Edit Replace RL? Cheap Fixes for State-Like Failures, Causal Evidence that RL Takes a Different Path, and the Unpredictability of Editability（**GitHub 报告 2026**）[[报告](https://github.com/HaogeBob/weight-edit-vs-rl)] ![GitHub stars](https://img.shields.io/github/stars/HaogeBob/weight-edit-vs-rl.svg?logo=github&label=Stars) · 在 Qwen3.5-0.8B 上比较秩一权重编辑与调优后的 GRPO。在 200 道预注册的 MATH-500 题上，作者自己的编辑得分 45.5%，GRPO 为 48.8%，算力约为后者的二十分之一；原先发布的编辑为 58.8%。从 GRPO 模型中去除编辑方向几乎没有影响，说明两者路径不同。在十个领域上，哪些失败可以靠编辑修复难以预测。论文为中文草稿，由 Claude 智能体完成实验与写作，未经人工核查。

- **[Weights That Lie]** `[权重读取]` `[对抗测试]` Weights That Lie: Exactly Function-Preserving Attacks on LLM Weight Readers, and a Canonicalization Defense（**GitHub 报告 2026**）[[报告](https://github.com/prem151105/weights-that-lie)] ![GitHub stars](https://img.shields.io/github/stars/prem151105/weights-that-lie.svg?logo=github&label=Stars) · 在完全不改变网络函数的前提下，隐藏或篡改 LLM 从权重中读到的信息。加入静默诱饵单元后，Claude Sonnet 5.5 在小网络上的正确率从 85% 跌至 5%；给出警示可恢复到 90%，完整规范化则使 Sonnet 恢复到 70%、Opus 5.5 恢复到 100%。所测网络仅 16 个隐藏单元，部分条件只有 8 至 10 次试验，且读取者均为 Claude 系列模型。

- **[Muse-Glimmer WSP]** `[量化对齐]` `[过度思考修复]` Muse-Glimmer-1.5-30B Zero-Training Weight-Space Programming (WSP) Bundle（**GitHub 报告 2026**）[[报告](https://github.com/l4rp7/muse-glimmer-wsp)] ![GitHub stars](https://img.shields.io/github/stars/l4rp7/muse-glimmer-wsp.svg?logo=github&label=Stars) · 面向 30B 的 Muse-Glimmer 模型的两个免梯度模块。按 INT4 量化分组重排 SwiGLU 神经元并叠加信赖域调节，使 INT4-G256 下 `down_proj` 的权重误差平均降低 5.9%，52 层全部改善。在第 48–51 层针对过度思考做对比对编辑后，12 道留出题答对 10 道（原模型为 9 道），中位 token 数减少 7.1%。作者自荐（[#30](https://github.com/Boom5426/Awesome-Weight-Space-Programming/issues/30)）；行为测试仅 12 道题、单个随机种子，差异在抽样误差范围内，两个模块都不使用 LLM 编辑器，也没有独立基线。

- **[What LLMs Learn About Model Weights]** `[权重读取]` `[消融分析]` What do LLMs Really Learn About Model Weights? A Stratification Approach to Examine Weight Space Programming（**LessWrong 帖子 2026**）[[报告](https://www.lesswrong.com/posts/WnL4nWrS2owzZfwiz)] [[代码](https://github.com/CCaptainX/wsp-replication)] ![GitHub stars](https://img.shields.io/github/stars/CCaptainX/wsp-replication.svg?logo=github&label=Stars) · 逐步删减游戏识别任务中的输入信息，以判断读取者究竟依赖什么。通道匿名、仅给第一层或仅给 1,000 个随机抽取的权重时，GPT-6 Astra 仍能说出游戏名称；权重被打乱后，它在 60 次中有 52 次拒绝作答。DeepSeek-V4.1-Flash 则依赖通道标签，并倾向于回答“吃豆人”。每种变体 15 次试验。

- **[Where Do LLM Editors Change Weights?]** `[基准审计]` `[编辑位置]` llm-weight-editing: where language-model editors change another model's weights（**GitHub 报告 2026**）[[报告](https://github.com/imaknas/llm-weight-editing)] ![GitHub stars](https://img.shields.io/github/stars/imaknas/llm-weight-editing.svg?logo=github&label=Stars) · 重新分析 IWIBench 公布的 330 条运行记录，发现没有任何得分来自对内部层的编辑：所有得分补丁都是靠改写词嵌入矩阵的行。在相同框架下，编辑内部神经元也能得分，Claude Fable 5.2 的三次运行即为例证，但其回复长度上限高于基准的设定。

- **[Compile, Learn, or Both?]** `[与 LoRA 对比]` `[副作用]` Compile, Learn, or Both? When Weight-Space Programming Helps, What It Breaks, and Why Combining It with LoRA Matters（**Zenodo 报告 2026**）[[报告](https://doi.org/10.5281/zenodo.24530420)] [[代码](https://github.com/Puneet-Bajaj-IITM/wsp-vs-lora)] ![GitHub stars](https://img.shields.io/github/stars/Puneet-Bajaj-IITM/wsp-vs-lora.svg?logo=github&label=Stars) · 在四个任务上比较 LLM 编写的编辑与 LoRA，任务所需知识从模型已具备到完全缺失不等，模型为 Qwen2.5-1.5B 与 SmolLM2-1.7B。编写的查表电路能完全记住虚构事实，却使 MMLU 从 59.6% 跌至 22.2%；需要学习更好的输入到答案映射时，LoRA 更优。在编写的编辑之上再训练 LoRA，只需十分之一的训练量即可在事实任务上达到 99–100%。

- **[Agentic WSP versus Fine-Tuning]** `[与 LoRA 对比]` `[预注册]` Agentic Weight-Space Programming as an Alternative to Fine-Tuning in Small Language Models（**Zenodo 报告 2026**）[[报告](https://doi.org/10.5281/zenodo.24214701)] · 将智能体编辑搜索重复六次，并在锁定的 GSM8K 题目上评测：准确率从 15.5% 升至 61.5–68%，各次运行的结果介于 58% 与 67% 之间。所得编辑优于耗用 13 倍 GPU 时间的 LoRA 基线，比关闭思考高 6.5–9 个百分点，但 token 用量约为其三倍。不用智能体的脚本化搜索未能成功，指令遵循能力也没有提升。

- **[Four Claude Editor Tiers]** `[编辑模型对比]` `[工具调用]` Can Claude Models Edit a Small Model's Weights? A Controlled Comparison of Four Editor Tiers on Multi-Turn Tool Use（**Zenodo 报告 2026**）[[报告](https://doi.org/10.5281/zenodo.24746051)] [[代码](https://github.com/ShaynHornik/claude-weight-editors)] ![GitHub stars](https://img.shields.io/github/stars/ShaynHornik/claude-weight-editors.svg?logo=github&label=Stars) · 让四个 Claude 模型在相同说明、相同工具和 20 次开发评测的预算下，编辑 Qwen3-0.6B 与 1.7B 以改进多轮工具调用，并以随机编辑、爬山搜索和重复惩罚作对照。在隐藏的 100 个测试任务上，0.6B 模型的轮次得分最多提高 0.067；在 1.7B 模型上，只有 Sonnet 5.5 与 Fable 5.2 带来改进。总体增益较小，也未随编辑模型的档次稳定上升。

- **[Beyond the Reach of Gradients]** `[网络构造]` `[精确验证]` Beyond the Reach of Gradients: LLM Agents Write Exact Weights Where Gradient Descent Fails（**Zenodo 报告 2026**）[[报告](https://doi.org/10.5281/zenodo.24100751)] · 探讨在梯度几乎无从发挥的架构中，LLM 能否直接写出完全正确的网络。对权重为三值、采用硬注意力的 Transformer，Claude Opus 在全部九个任务（45 次尝试全部成功）和十个随机任务上写出精确网络；而在六个可比任务中的五个上，无辅助及同等规模的梯度训练均未找到精确解。作者并不主张这些网络无法训练，也不主张该效应能随规模扩展。

- **[How Far Can Agents Get?]** `[预注册]` `[负面结果]` How Far Can Agents Get by Writing a Language Model's Weights? A pre-registered measurement against SGD on TinyStories（**Zenodo 报告 2026**）[[报告](https://doi.org/10.5281/zenodo.24423264)] · Claude Opus 5.5 智能体在不用梯度、也不评估损失的条件下，写出一个单层纯注意力 TinyStories 语言模型的全部权重。预注册目标是填补二元语法模型与 SGD 之间一半的差距，结果未达到：所写模型仅填补 17.7%（损失 3.581，下限模型为 3.904，SGD 为 2.079），加入 50 次前向反馈后为 27%。模型能够复制并跟踪结构，但不能依据上下文预测新内容。

- **[Replacing Trained Components with Written Weights]** `[机制检验]` `[负面结果]` Replacing trained components with written weights: agents compress the reachable function instead of writing the mechanism（**Zenodo 报告 2026**）[[报告](https://doi.org/10.5281/zenodo.24659985)] · 要求智能体用附带依据、描述长度仅为原来十分之一的手写权重，替换已训练模型的组件。在小型算法模型上，多数替换只是在实际会遇到的输入上复制原函数，没有一个通过严格的“机制”检验；在 TinyStories 模型上，30 个替换均未能把损失增幅控制在 1% 以内。一个不涉及任何理解、只利用数据的压缩方法效果并不逊色。

- **[WSP on Qwen3-ASR]** `[语音识别]` `[随机对照]` Weight-Space Programming on Qwen3-ASR-0.6B: Nine Independent Agent Edits, Random-Direction Controls, and a Missing Attention Mask（**Zenodo 报告 2026**）[[报告](https://doi.org/10.5281/zenodo.23976685)] [[项目主页](https://huggingface.co/tahaenesaslanturk/Qwen3-ASR-0.6B-weight-space-programming)] · 九个独立智能体分别编辑 Qwen3-ASR-0.6B，以消除其“识别不出语言”的失败。每个编辑都减少了失败，在 27 组比较中有 26 组优于范数匹配的随机方向，其中六个智能体找到了相同的两个解码器注意力头。有四个编辑使词错误率上升 0.24 至 0.40 个百分点。只要恢复推理代码中遗漏的音频注意力掩码，不改动任何权重，修复效果也大致相同。

- **[Blinded Shortcut Repair in a Genomics CNN]** `[预注册]` `[权重读取]` Can an LLM agent detect and repair a planted shortcut in a genomics CNN without data? A preregistered, blinded test of weight-space programming（**Zenodo 报告 2026**）[[报告](https://doi.org/10.5281/zenodo.24040592)] [[代码](https://github.com/brunicardoso/weight-space-programming-genomics)] ![GitHub stars](https://img.shields.io/github/stars/brunicardoso/weight-space-programming-genomics.svg?logo=github&label=Stars) · 在 56 次盲法、预注册的会话中，向 Claude Opus 5.5 提供 28 个基因组学网络的权重，其中 18 个植入了捷径特征，10 个为干净网络。检出能力高于随机水平（D = 0.396，95% 区间 0.021 至 0.792），但完全依赖“poly-A 序列”这一种答案，且所有正确检出都出自在本地运行过部分网络的会话。36 次修复尝试中仅 2 次成功。

- **[Writing Game Strategies into Weights]** `[网络构造]` `[精确评估]` Writing game strategies straight into neural-network weights（**技术博客 2026**）[[报告](https://sy4411-sudo.github.io/weight-space-programming/)] [[代码](https://github.com/sy4411-sudo/weight-space-programming)] ![GitHub stars](https://img.shields.io/github/stars/sy4411-sudo/weight-space-programming.svg?logo=github&label=Stars) · 让 GPT-6 Astra 在不使用工具的情况下，把小型不完全信息博弈的混合策略直接写成权重，并在 224 次运行中精确计算可利用度。所写网络的中位水平相当于反事实遗憾最小化算法迭代 23 至 83 次，在四种博弈中均优于用 4,096 局对局做的模仿学习。一项事先固定的论断未能成立（Goofspiel 上 10 次中 8 次）；要求改进网络时，模型只有在被告知可利用度后才真正改写权重。

- **[Scaler 1]** `[训练编辑模型]` `[开放权重]` Scaler 1: Weight Space Programming is a Learnable Skill（**alphaXiv 报告 2026**）[[报告](https://www.alphaxiv.org/abs/2612.scaler-1)] [[项目主页](https://weightlabs.ai/scaler/1)] [[代码](https://github.com/HassamGani/halo/tree/scaler-1)] ![GitHub stars](https://img.shields.io/github/stars/HassamGani/halo.svg?logo=github&label=Stars) · 用 353 条经验证的权重编程记录（其中 156 条来自 GPT-5.4）为 Inkling-2-Mini 训练了一个秩 32 的 LoRA。在 252 个留出任务上，平均得分从 0.443 升至 0.602（差值 0.160，95% 区间 0.087 至 0.232），解出任务从 112 个增至 151 个，但动力学控制类任务从 10 个降至 7 个。基准由作者自建，且未给出前沿模型的对比结果。

- **[WSP-Harness]** `[智能体工具]` `[运行方差]` WSP-Harness: Fanning the Sparks of Weight-Space Programming（**技术博客 2026**）[[报告](https://huggingface.co/blog/jpacifico/fanning-the-sparks-of-weight-space-programming)] [[代码](https://github.com/jpacifico/wsp-harness)] ![GitHub stars](https://img.shields.io/github/stars/jpacifico/wsp-harness.svg?logo=github&label=Stars) · 一个开源框架，负责管理前向计算预算，并让编辑智能体分支、比较候选编辑。借助该框架，GPT-6 Astra 在 10、25、50 次前向预算下的 MATH-500 得分为 35.7%、49.6%、57.6%，原研究为 12.3%、14.1%、48.1%。四次完全相同的 11 次前向会话得分在 30.8% 与 39.4% 之间，其中一个编辑还使关闭思考时的准确率从 46.0% 降至 31.9%。

- **[WSP with Claude Mythos]** `[独立复现]` `[植入电路]` Weight-Space Programming with Claude Mythos: Weight Edits and Implanted Circuits in a 0.8B Language Model, with Transfer to an Engineering Surrogate（**Zenodo 报告 2026**）[[报告](https://doi.org/10.5281/zenodo.24036187)] [[项目主页](https://huggingface.co/keyvan-ai/Mythos-WSP-Qwen3.5-0.8B)] · 以 Claude Mythos 5.1 为编辑者重做 Qwen3.5-0.8B 实验。十次前向得到的秩 3 投影使 MATH-500 从 7.3% 升至 32.5%，第二次会话改造四个 MLP 单元后达到 58.7%，关闭思考为 42.8%。另有一项编辑使热学代理模型的误差降至 0.17 K，优于微调，但不及用 5,000 次仿真重新训练的结果（0.07 K）。

- **[Rank-One Self-Edits]** `[自编辑]` `[迁移检验]` Rank-One Self-Edits Transfer Within a Problem Family, Not Across Tasks: Finding the Decisive Token Is Not What Makes Them Work（**Zenodo 报告 2026**）[[报告](https://doi.org/10.5281/zenodo.24740163)] · 检验小型代码模型能否用无梯度的秩一编辑修复自身。在 MBPP+ 上，这类编辑修复了 91 个可解失败中的 50 个，但在随机位置编辑也能修复 47 个，且无法迁移到无关任务。在同一参数化模板内，叠加多个编辑使未见变体的通过数从 292 个中的 44 个升至 217 个，范数匹配的噪声则无效；从 Qwen3.5-0.8B 到 9B 均呈现这一规律。

- **[Reading the Weights of EEG Decoders]** `[权重读取]` `[预注册]` Reading the weights: a language model audits and repairs EEG decoders without data（**Zenodo 报告 2026**）[[报告](https://doi.org/10.5281/zenodo.23958758)] · 仅凭训练好的脑电解码器权重，语言模型就指出了全部八个真实解码器所依赖的信号；被判定为依赖眼动的解码器，在另一个包含 52 人的数据集上低于随机水平。不使用数据的权重编辑去除了 CBraMod 的眼动捷径，使该数据集上的准确率从 46.7% 升至 60.4%。在植入线索的封存测试中，模型起初不如一个简单的权重统计量（21 个中答对 14 个对 20 个），直到获得训练前后的权重差才追平。

- **[Closed-form Neuron Rewrites]** `[直接编辑]` `[权重取证]` Closed-form neuron rewrites in open-weight LLMs: a constructive Gemma-4-12B edit by a frontier agent, a covert Qwen3.8-27B implant, and what a reference-free weight scan sees（**Zenodo 报告 2026**）[[报告](https://doi.org/10.5281/zenodo.24156364)] [[代码](https://github.com/ValerioDolci/frontier-weight-edit)] ![GitHub stars](https://img.shields.io/github/stars/ValerioDolci/frontier-weight-edit.svg?logo=github&label=Stars) · Claude Opus 5.5 改写 Gemma-4-12B 的 4 至 8 个神经元，以改变意大利语翻译中的一处时态选择：不期望的形式在一个测试集上从 26% 降至 5%，在另一个上从 32% 降至 16%，200 条通用译文中有 182 条保持不变，对照 LoRA 仅 120 条不变。后续分析表明，只需把一个已有神经元的输出权重加倍即可取得相近效果。范数扫描能找出另一模型中的隐蔽植入，但可被重新缩放规避。

- **[Agentic Weight-Space Editing]** `[拒答编辑]` `[独立核验]` Agentic Weight-Space Editing: When Agents Rewrite a Model’s Weights（**alphaXiv 预印本 2026**）[[报告](https://doi.org/10.83249/kbdp-xn28)] [[项目主页](https://www.alphaxiv.org/abs/2611.agentic-weight-space-editing)] · 要求两个智能体对 Gemma-4-31B-it 做一项范围很窄的改动：不再拒绝网络安全类请求，同时保留其他拒答与通用能力。前沿智能体发现网络安全拒答与一般拒答共用同一方向，于是构造了由检测器控制的门控编辑，并通过了事先写定的判定规则；开放权重智能体沿用标准做法，损失更大。只有独立核验才能看出哪些编辑可靠，两个编辑后的检查点均未公开。

- **[Where Should Gradients Go?]** `[混合权重编程]` `[引导式微调]` Where Should Gradients Go? Weight-Space Programming for Guided Gradient Descent（**技术博客 2026**）[[博客](https://sajeedmehrab.github.io/blog/where-should-gradients-go/)] · 混合权重空间编程利用由 LLM 驱动、不用梯度的权重编辑，寻找与任务相关的优化子空间，再在其中进行基于梯度的微调。已在 CLIP、SAM3 和视觉语言模型上尝试。

- **[Written, Not Trained]** `[故障检测]` `[单错误修复]` Written, Not Trained: An LLM Repairs a Deployed Fault Detector from a Single Error, and the Repair Carries Over to New Machines（**Zenodo 报告 2026**）[[报告](https://doi.org/10.5281/zenodo.24950205)] [[代码](https://github.com/RobertoVetere/t2w-llm-sweep)] ![GitHub stars](https://img.shields.io/github/stars/RobertoVetere/t2w-llm-sweep.svg?logo=github&label=Stars) · 仅凭一个漏检的滚道故障窗口和五个健康窗口，Claude Opus 5.5、Claude Sonnet 5.5 与 Qwen3.8-27B 智能体不用梯度改写一个由 LLM 编写的小型轴承故障检测网络，恢复被删除的类别（干净 CWRU 测试上提升 77 至 86 个百分点），并在该测试及另外五台机器的平均结果上胜过梯度、原型、峭度规则和 CNN 等对手。滚珠故障仍是难点；有二十个样本时，梯度微调在 CWRU 上持平或更优。

- **[WSP of LoRA Adapters]** `[LoRA 适配器]` `[闭式读出]` Weight-Space Programming of LoRA Adapters（**Zenodo 报告 2026**）[[报告](https://doi.org/10.5281/zenodo.24816051)] · Claude Opus 5.5 以训练样本激活上的岭回归求出 LoRA 权重（有监督的闭式拟合，不用梯度）。在 Qwen3-0.6B 的 Banking77 上，于 Adam 训练第 10 步写入一个末层读出，到第 100 步即达到常规训练第 300 步的测试准确率，KL 约为一半；更高学习率到第 150 步追平，在 SmolLM2-135M 上则与该编辑效果相当。从零写出的完整适配器比训练低约 0.2；每组仅一次运行。

- **[Weight-Space Repair]** `[修复验收]` `[脱靶退化]` Accepting Weight-Space Repairs: Off-Target Regressions in Weight-Space Programming（**Zenodo 报告 2026**）[[报告](https://doi.org/10.5281/zenodo.24763214)] [[代码](https://github.com/ayushh0110/Weight-Space-Repair)] ![GitHub stars](https://img.shields.io/github/stars/ayushh0110/Weight-Space-Repair.svg?logo=github&label=Stars) [[PyPI](https://pypi.org/project/wsr/0.1.1/)] · 以 Claude Opus 5.5 为智能体、在三个 0.5B–1.5B 模型上，75 个提升了目标指标的候选中有 45 个破坏了非目标护栏，其中标准基线的 11 个中占 10 个；评审器（留出集符号检验加护栏）对 210 个随机候选一个也未接受。多数获接受的修复（29 个中 22 个）是推理时的探针门控引导，而非权重文件；语言类权重补丁则用 Adam 拟合。

- **[Handwritten Weights]** `[能力写入]` `[算术嫁接]` Handwritten Weights: Writing New Capabilities into a Pretrained Language Model by Hand（**Zenodo 报告 2026**）[[报告](https://doi.org/10.5281/zenodo.24713989)] [[代码](https://github.com/RobertoVetere/handwritten-weights)] ![GitHub stars](https://img.shields.io/github/stars/RobertoVetere/handwritten-weights.svg?logo=github&label=Stars) · Claude 为 stories15M 手写权重：在冻结模型旁嫁接一个 7 层、800 个权重的电路，使 GPT-3 加减法基准在单一提示模板下从 0% 升至 100%，故事文本上的输出保持不变；只改动已有权重则教会七个首都（留出改写句上从 0% 到 91.4%）和一位数加法（精确答案从 6.3% 到 27.5%）。仅一个模型、一次会话，没有其他方法作基线；91.4% 的版本在 65% 的未教国家提示上也会给出某个已教首都。

- **[Installed, Not Trained]** `[程序安装]` `[纸带机]` Installed, not trained: plugging programs into a model's weights（**Zenodo 报告 2026**）[[报告](https://doi.org/10.5281/zenodo.24570919)] [[项目](https://dtsbourg.me/en/articles/installed-not-trained)] · 以闭式计算的编辑把 Qwen3.5-4B-Base 第一层的一个 delta-rule 循环注意力头改造成纸带机，使模型无误写出十盘汉诺塔的完整解（1,023 步）；带示例提示的原模型在四盘上六次仅成功一次，在一至六盘上训练的 LoRA 到七盘即失败。在英文与代码文本上，补丁的代价与删除该注意力头相同。仅测一个模型且需全精度运行；编辑由 Claude 与作者经多次尝试写成。

- **[Knowing Is Not Committing]** `[复现]` `[真值门控反射]` Knowing Is Not Committing: Replicating MIT's weight-space edit and programming a truth-gated reflex into a 0.8B reasoning model（**Zenodo 报告 2026**）[[报告](https://doi.org/10.5281/zenodo.24601235)] [[代码](https://github.com/NeoCortex0815/knowing-is-not-committing)] [[WT-A 权重](https://huggingface.co/NeoCortex0815/Qwen3.5-0.8B-WT-A)] [[R-MLP 权重](https://huggingface.co/NeoCortex0815/Qwen3.5-0.8B-R-MLP)] ![GitHub stars](https://img.shields.io/github/stars/NeoCortex0815/knowing-is-not-committing.svg?logo=github&label=Stars) · 重建 *Sparks* 中的数学推理死循环修复编辑，并以拟合的真值探针为门控，向 16 个 MLP 神经元写入收尾反射，该反射在新题上的准确率低于原编辑。将预训练基座的 MLP 块拷回后训练模型可恢复在正确答案处收尾，但指令遵循下降。

- **[Auto-WSP Part 1]** `[自我读取]` `[训练型读取器]` Auto Weight-Space Programming (Part 1): Defining the Problem and Initial Experiments（**技术博客 2026**）[[博客](https://atharva-naik.github.io/blog/awsp-part-1/)] [[代码](https://github.com/atharva-naik/auto-weight-space-programming)] ![GitHub stars](https://img.shields.io/github/stars/atharva-naik/auto-weight-space-programming.svg?logo=github&label=Stars) · 经 LoRA 训练的 Qwen3.5-4B 读取自身未见 MLP 神经元的 128 维切片（四选一测试 99.8%，打乱数字后为 26.3%）；写权重、电路追踪和激活预测仍接近随机水平。

- **[EditLens]** `[机制审计]` `[复现]` What Did Astra's Edit Actually Do?（**技术博客 2026**）[[博客](https://xxlya.github.io/editlens/)] [[代码](https://github.com/assassin808/edit-lens)] ![GitHub stars](https://img.shields.io/github/stars/assassin808/edit-lens.svg?logo=github&label=Stars) — 检验循环修复的机制解释，并区分权重交换与激活修补。

- **[Fable WSP Replication]** `[复现]` `[跨模型对比]` Claude Fable 5.2 can do "weight-space-programming" about as well as GPT-6 Astra（**LessWrong 帖子 2026**）[[帖子](https://www.lesswrong.com/posts/wg3K6xFFTdM6RmRgn/claude-fable-5-2-can-do-weight-space-programming-about-as)] [[数据](https://huggingface.co/datasets/shawnghu/fable-weight-space-programming)]

- **[Gradient-Free Diffusion Weight Editing]** `[LLM 编辑]` `[概念擦除]` An LLM Erases a Concept by Editing Diffusion Weights Directly, Without Gradients（**alphaXiv 研究报告 2026**）[[报告](https://www.alphaxiv.org/abs/2611.gradient-free-diffusion-weight-editing)] [[博客](https://huggingface.co/blog/javadtaghia/an-llm-erases-a-concept-by-editing-diffusion-weigh)]

- **[Sycophancy Repair by Weight Editing]** `[直接编辑]` `[迎合行为]` `[预注册]` Repairing sycophancy in Qwen2.5-0.5B by editing its weights, with Claude Opus 5.5 as the editor and a blind test split（**技术博客 2026**）[[博客](https://say43.github.io/2026/11/05/repairing-sycophancy.html)] [[代码](https://github.com/Say43/Weight-Space-Programming)] ![GitHub stars](https://img.shields.io/github/stars/Say43/Weight-Space-Programming.svg?logo=github&label=Stars)

- **[Evidence-Scope Critique]** `[批评]` `[证据范围]` The 'Astra can read and write weights to improve Qwen' post is misleading（**技术博客 2026**）[[博客](https://honnibal.dev/blog/astra-read-write-misleading)]

- **[Sparks of Weight-Space Programming]** `[权重读取]` `[直接编辑]` Sparks of Weight-Space Programming: LLMs Can Natively Read & Write Neural Network Weights（**技术博客 2026**）[[博客](https://rikiyat.github.io/blog/weight-space-programming/)] [[日志](https://github.com/RikiyaT/lm_understand-logs)] ![GitHub stars](https://img.shields.io/github/stars/RikiyaT/lm_understand-logs.svg?logo=github&label=Stars)

- **[Independent Edit Composition]** `[独立复现]` `[组合]` Independently Discovered Weight Edits Compose: A Replication and Extension of Weight-Space Programming（**GitHub 报告 2026**）[[代码](https://github.com/ajaygrover/weight-space-programming-stacking)] ![GitHub stars](https://img.shields.io/github/stars/ajaygrover/weight-space-programming-stacking.svg?logo=github&label=Stars)

- **[Robot VLA Weight Editing]** `[机器人策略]` `[直接编辑]` Opus 5.5 makes π0.5 move faster and smoother by editing its weights（**技术报告 2026**）[[代码](https://github.com/Cuzyoung/robotics-weight-editing)] ![GitHub stars](https://img.shields.io/github/stars/Cuzyoung/robotics-weight-editing.svg?logo=github&label=Stars)

- **[Policy Surgery]** `[强化学习控制]` `[权重编辑]` Policy Surgery：对已有控制策略进行程序化权重修复（**GitHub 项目 2026**）[[代码](https://github.com/latentpaths/policy-surgery)] ![GitHub stars](https://img.shields.io/github/stars/latentpaths/policy-surgery.svg?logo=github&label=Stars)
<!-- AUTO:END reports -->

<a id="weight-centric-inspirations"></a>
## 🧭 权重相关研究：超越编辑的灵感来源

未来的权重编程不必只从模型编辑论文中寻找灵感。新增的 **[权重相关研究](docs/weight-centric-research_zh.md)** 系列把权重作为可理解、可表征、可生成、可组合和可保护的对象。这些论文提供**方法启发与比较基线**，不等于直接 WSP。

**现收录 102 篇，分成六条研究线：**

| 研究线 | 关键问题 |
| --- | --- |
| 权重几何与对称性 | 等价参数化的网络如何比较、对齐与迁移计算？ |
| 权重读取与表征 | 不依赖原任务数据，能从权重中读出什么？ |
| 权重生成与合成 | 能否直接生成可用的网络或参数子块？ |
| 权重算术与合并 | 多次参数更新如何组合、为何相互干扰？ |
| 结构化参数与机制定位 | 应该修改哪些权重方向、神经元或子空间？ |
| 持续能力积累与保护 | 如何引入新能力而不破坏已有能力？ |

[**进入中文阅读系列**](docs/weight-centric-research_zh.md) · [English](docs/weight-centric-research.md)

<a id="related-research"></a>
## 🔗 相关研究

<!-- AUTO:START related -->
这些相邻方法可启发权重编程，但不应自动归类为由大模型直接完成的权重空间编程。

### 神经程序编译与权重生成

学习型编译器、超网络和适配器生成器，以及将程序直接编译为网络参数的方法。

- **[Looped Transformers]** `[构造权重]` `[可编程计算机]` Looped Transformers as Programmable Computers（**ICML 2023**）[[论文](https://arxiv.org/abs/2301.13196)]

- **[Transformer VM]** `[程序编译]` `[WebAssembly]` Can LLMs be computers?（**Percepta 技术博客 2026**）[[论文](https://www.percepta.ai/blog/can-llms-be-computers)] [[项目主页](https://www.percepta.ai/blog/constructing-llm-computer)] [[代码](https://github.com/Percepta-Core/transformer-vm)] ![GitHub stars](https://img.shields.io/github/stars/Percepta-Core/transformer-vm.svg?logo=github&label=Stars)

- **[A CPU Inside an LLM]** `[电路编译器]` `[精确算术]` A CPU Inside an LLM: Zero-Gradient Compilation of Exact Circuits into Pretrained Weights（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2611.26450)] · 五阶段编译器把 4 至 8 位加、减、乘法的闭式电路写入 Granite 4.2 3B 和 Qwen 3.5 4B，不用梯度，也不用样例。六位数运算准确率达 99.17% 和 100%，而用 1.28 万样本训练的 LoRA 为 42.2% 和 61.7%。方法会加宽模型，且不由语言模型编辑；其中一种输出格式曾使 60 道 GSM8K 题的准确率从 68.3% 降至 36.7%，改用新格式后恢复。

- **[Decompiling Transformers to RASP]** `[反编译]` `[RASP]` Discovering Interpretable Algorithms by Decompiling Transformers to RASP（**ICML 2026**）[[论文](https://arxiv.org/abs/2602.08857)] [[代码](https://github.com/lacoco-lab/decompiling_transformers)] ![GitHub stars](https://img.shields.io/github/stars/lacoco-lab/decompiling_transformers.svg?logo=github&label=Stars)

- **[CLAM]** `[参数记忆]` `[循环超网络]` Instant Weight-Space Consolidation for Long-Term Memory in LLMs（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2611.20759)] — 训练循环超网络，将会话激活编译为持续携带的 LoRA 记忆，并结合情景缓冲区；部署时无梯度，但生成器须针对基础模型训练。

- **[Adapters as Data]** `[LoRA]` `[权重表征]` Adapters as Data: The Latent Space of LoRAs（**NeurIPS 2026 研讨会**）[[论文](https://arxiv.org/abs/2611.07775)]

- **[SkillSmith]** `[参数化技能合成]` `[前缀微调]` SkillSmith: Learning to Compose Parametric Skills and Textual Knowledge（**arXiv 2026**）[[论文](https://arxiv.org/abs/2607.27497)]

- **[Program-as-Weights]** `[神经编译器]` `[可复用程序]` Program-as-Weights: A Programming Paradigm for Fuzzy Functions（**NeurIPS 2026**）[[论文](https://arxiv.org/abs/2607.02512)] [[代码](https://github.com/programasweights/programasweights-python)] ![GitHub stars](https://img.shields.io/github/stars/programasweights/programasweights-python.svg?logo=github&label=Stars) [[项目](https://programasweights.com/research/)]

- **[Compile by Training]** `[神经编译器]` `[适配器训练]` Compile by Training: Turning Natural-Language Specifications into Local Neural Functions（**EMNLP 2026 System Demonstrations**）[[论文](https://aclanthology.org/2026.emnlp-demos.78/)] [[预印本](https://arxiv.org/abs/2609.04199)] [[代码](https://github.com/programasweights/compile-by-training)] ![GitHub stars](https://img.shields.io/github/stars/programasweights/compile-by-training.svg?logo=github&label=Stars)

- **[Infinite-Parameter LLMs]** `[超网络]` `[在线适应]` Infinite-Parameter LLMs: Generating and Adapting Weights from Live Data（**arXiv 2026**）[[论文](https://arxiv.org/abs/2609.18842)]

- **[DISC]** `[超网络]` `[策略生成]` DISC: Decoupling Instruction from State-Conditioned Control via Policy Generation（**RSS 2026**）[[论文](https://arxiv.org/abs/2605.20856)] [[代码](https://github.com/ReNginx/DISC)] ![GitHub stars](https://img.shields.io/github/stars/ReNginx/DISC.svg?logo=github&label=Stars)

- **[Doc-to-LoRA]** `[超网络]` `[上下文内化]` Doc-to-LoRA: Learning to Instantly Internalize Contexts（**ICML 2026**）[[论文](https://proceedings.mlr.press/v306/charakorn26a.html)] [[预印本](https://arxiv.org/abs/2602.15902)] [[代码](https://github.com/SakanaAI/doc-to-lora)] ![GitHub stars](https://img.shields.io/github/stars/SakanaAI/doc-to-lora.svg?logo=github&label=Stars)

- **[Text-to-LoRA]** `[超网络]` `[任务适应]` Text-to-LoRA: Instant Transformer Adaption（**ICML 2025**）[[论文](https://proceedings.mlr.press/v267/charakorn25a.html)] [[预印本](https://arxiv.org/abs/2506.06105)] [[代码](https://github.com/SakanaAI/text-to-lora)] ![GitHub stars](https://img.shields.io/github/stars/SakanaAI/text-to-lora.svg?logo=github&label=Stars)

- **[Neural Programs in Weight Space]** `[程序合成]` `[元学习]` End-to-End Synthesis of Neural Programs in Weight Space（**ICLR 2025 Workshop on Neural Network Weights as a New Data Modality**）[[论文](https://openreview.net/forum?id=tzf3XUg0Q5)]

- **[Learning Transformer Programs]** `[可解释设计]` `[程序提取]` Learning Transformer Programs（**NeurIPS 2023**）[[论文](https://arxiv.org/abs/2306.01128)] [[代码](https://github.com/princeton-nlp/TransformerPrograms)] ![GitHub stars](https://img.shields.io/github/stars/princeton-nlp/TransformerPrograms.svg?logo=github&label=Stars)

- **[Tracr]** `[程序编译]` `[手工构造权重]` Tracr: Compiled Transformers as a Laboratory for Interpretability（**NeurIPS 2023**）[[论文](https://arxiv.org/abs/2301.05062)] [[代码](https://github.com/google-deepmind/tracr)] ![GitHub stars](https://img.shields.io/github/stars/google-deepmind/tracr.svg?logo=github&label=Stars)

- **[PPUDA]** `[参数预测]` `[图超网络]` Parameter Prediction for Unseen Deep Architectures（**NeurIPS 2021**）[[论文](https://arxiv.org/abs/2110.13100)] [[代码](https://github.com/facebookresearch/ppuda)] ![GitHub stars](https://img.shields.io/github/stars/facebookresearch/ppuda.svg?logo=github&label=Stars)

- **[RASP]** `[编程语言]` `[Transformer 计算]` Thinking Like Transformers（**ICML 2021**）[[论文](https://arxiv.org/abs/2106.06981)] [[代码](https://github.com/tech-srl/RASP)] ![GitHub stars](https://img.shields.io/github/stars/tech-srl/RASP.svg?logo=github&label=Stars)

### 模型编辑与权重空间基础

研究知识与行为修改、参数增量复用、对称性以及网络权重表征。

- **[Closed-Form Edit Controls]** `[Behavior Editing]` `[Negative Transfer]` Behavioral Control and Capability Transfer with Closed-Form Weight Edits in Language Models（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.45750)] · 基于激活的解析编辑能改变 Qwen/DeepSeek 行为，但 MMLU 下降 0.8–5.9 个百分点，代码评测未能证实新增技能.

- **[The Scalpel Edit]** `[Production Ranker]` `[Least-Squares Edit]` The Scalpel Edit: Targeted Weight Editing for LLM Rankers in Tencent Yuanbao Search（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.40698)] · 约束最小二乘编辑 1.32B 搜索排序模型；独立的两周在线 A/B 测试报告质量改善。属于闭式参数修复，不是 LLM 权重程序.

- **[LoopEdit]** `[Loop Repair]` `[Optimization]` LoopEdit: Breaking Reasoning Loop Attractors via Single-Token Weight Editing（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.48787)] · 优化式编辑在 Qwen 变体中减少约 79.5%–90.7% 的诊断推理循环；不是由 LLM 编写的纯免梯度 WSP.

- **[Cross-Species Aging WSP]** `[Single-Cell Transfer]` `[Preservation]` Weight-Space Programming for Cross-Species Aging Clocks: Plato-Inspired Alignment and Pareto Trade-offs in Single-Cell Foundation Models（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.41682)] · 在 scGPT/Geneformer 上测试监督式解析对齐和读出编辑；严格保护原始人类性能时，跨物种收益微弱或为负，且并未评估 LLM 编辑智能体.

- **[WSP for Super-Resolution]** `[Program-Guided Adaptation]` `[Gradient Fine-Tuning]` Weight-Space Programming for Super-Resolution under Unknown Imaging Degradations（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.44284)] [[代码](https://github.com/lizhuangzi/WSPSR)] ![GitHub stars](https://img.shields.io/github/stars/lizhuangzi/WSPSR.svg?logo=github&label=Stars) · 智能体编写退化诊断及适应程序，但 26 个有效会话全部使用梯度微调所有层。属于程序引导的混合适应，而非纯免梯度写权重.

- **[Handcrafted Backdoors]** `[手工权重编辑]` `[安全]` Handcrafted Backdoors in Deep Neural Networks（**NeurIPS 2022（Oral）**）[[论文](https://arxiv.org/abs/2106.04690)]

- **[Localization vs. Editing]** `[因果追踪]` `[编辑定位]` Does Localization Inform Editing? Surprising Differences in Causality-Based Localization vs. Knowledge Editing in Language Models（**NeurIPS 2023（Spotlight）**）[[论文](https://arxiv.org/abs/2301.04213)] [[代码](https://github.com/google/belief-localization)] ![GitHub stars](https://img.shields.io/github/stars/google/belief-localization.svg?logo=github&label=Stars)

- **[Lazarus]** `[供应链安全]` `[休眠神经元]` Lazare, veni foras: Reprogramming Dormant Neurons to Backdoor AI Agents（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2611.15118)] · 研究表明，只需编辑末层不到十个休眠神经元，就能在 8B 至 31B 的智能体模型中植入触发式行为；权重以闭式方法设定，也可再用梯度细化。作者称核心思路由 Claude Code 自主发现。其检测器能检出 91.4% 的被编辑测试模型，误报率 9.7%，但只针对这一类编辑，且攻击是在已录制的上下文中评估，并非实际运行。

- **[Reverse-Engineering Model Editing]** `[编辑反推]` `[隐私]` Reverse-Engineering Model Editing on Language Models（**ICML 2026**）[[论文](https://arxiv.org/abs/2602.10134)] [[代码](https://github.com/reanatom/EditingAttack)] ![GitHub stars](https://img.shields.io/github/stars/reanatom/EditingAttack.svg?logo=github&label=Stars)

- **[WeFix]** `[视觉语言模型去偏]` `[闭式编辑]` What, Where, Why: Explainable Weight-Space Debiasing of Vision-Language Models（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.18990)]

- **[StratEdit]** `[Fisher 静态编辑]` `[过度思考修复]` StratEdit: Curbing Overthinking Across 8B-550B LLMs via <0.3% Static Weight Edits Without RL（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.04220)] · 沿与长度耦合的 Fisher 方向做一次无需答案的静态更新，在 8B、35B、284B 和 550B 四个规模上改动不到 0.3% 的主干权重（由 0.281% 降至 0.030%）。在 550B 模型的九个基准上，平均输出缩短 21.15%，准确率提高 2.17 个百分点，同一权重增量可直接用于后续检查点。方法依赖梯度且不使用语言模型，属于循环与长度修复的基线，不归作免梯度 WSP。

- **[Generator-Gap Repair]** `[Fisher 方向引导]` `[喷注标记]` Bridging the generator gap: weight-space repair of neural networks for jet tagging with Fisher steering（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.00181)] · 以 Fisher scouting 选出对 Herwig/Pythia 切换最敏感的两层，再在带标签的目标喷注上用 L-BFGS 拟合 K 个 Fisher 方向系数和两个 logit 重标定系数。使用 10,000 个喷注时，五个方向可恢复 ParticleNet 在 70% 夸克效率下胶子拒绝因子差距的 0.39（Herwig→Pythia）和 0.50（Pythia→Herwig），全网络微调为 0.55 和 0.65。层筛选另用 100,000 个带标签喷注；方法依赖梯度且不使用语言模型，属于修复基线，不归作免梯度 WSP。

- **[VEFR]** `[梯度引导搜索]` `[基于模拟的推断]` Post-training weight repair for simulation-based inference（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2611.41264)] · 以梯度提议和进化搜索修改已训练的似然比网络，仅当配对模拟拟合改善希格斯耦合估计时才保留编辑。18 个网络在新的模拟数据集上均有改善，但 32 次事件重采样中有一次平均收益反转。搜索由梯度驱动且不使用语言模型，属于修复基线，不归作免梯度 WSP。

- **[Repair-Support Backdoor]** `[投影梯度]` `[编辑审计]` A Useful Weight Repair Can Carry a Second Behaviour in the Same Coordinates（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2611.38350)] · 在已发布 p50c 修复的 130,188 个坐标内以投影 Adam 加入触发条件标记（IFEval 触发 268/283，无触发 0/283），MATH-500 为 50.5%，修复本身为 51.5%。属于梯度构造的存在性证明，并非语言模型编写的编辑；预设界值下的指令遵循保持尚未确立。

- **[Tiny Gradient Loop Repair]** `[梯度基线]` `[循环机制]` A Bias in Disguise: Tiny Gradient Edits Stop a Small Language Model's Thinking Loops and Complement a Frontier Model's Weight Edit（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2611.33133)] — 用稀疏梯度编辑及常量残差偏移补充已发布的 WSP 补丁；属于训练基线，收益依赖解码预算，不归作免梯度 WSP。

- **[Ethical-Priority Weight Edits]** `[探索性对照]` `[显式权衡机制]` Can Weight-Space Programming Alter Learned Ethical Priorities?（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2611.24330)] — 在概念监督读取器中，以预先指定的编辑改变已拟合的权衡；独立盲测编辑阶段尚未运行，不能据此声称发现通用大模型的伦理机制。

- **[HypoLoop]** `[反馈驱动编辑]` `[数值求解]` HypoLoop: Revising Weight-Editing Plans from Scientific Feedback（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.23718)] [[代码](https://github.com/limengran98/HypoLoop)] ![GitHub stars](https://img.shields.io/github/stars/limengran98/HypoLoop.svg?logo=github&label=Stars) — 在 22 项科学任务上利用连续实验反馈修订编辑位置与拟合规则；补丁由数值求解器拟合（部分使用梯度优化），属于相关模型编辑，不等同于免梯度能力安装。

- **[SWEET]** `[免训练编辑]` `[机制定位]` SWEET: Mitigating Spurious Feature Reliance in LLM Reasoning via Weight Editing（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.10974)] — 通过反事实激活方向定位并抑制虚假相关行为；属于相关机制编辑方法，不等同于智能体编写的权重程序。

- **[Tree-Ising]** `[免训练编辑]` `[离散优化]` Tree-Ising: Repairing Language Models with Bit-Level Ising Edits（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.14210)]

- **[A Survey of Weight Space Learning]** `[综述]` `[权重空间学习]` A Survey of Weight Space Learning: Understanding, Representation, and Generation（**arXiv 2026**）[[论文](https://arxiv.org/abs/2603.10090)] [[代码](https://github.com/Zehong-Wang/Awesome-Weight-Space-Learning)] ![GitHub stars](https://img.shields.io/github/stars/Zehong-Wang/Awesome-Weight-Space-Learning.svg?logo=github&label=Stars)

- **[TensorMutation]** `[权重空间学习]` `[模型变异]` TensorMutation: Learning Weight-Space Mutations of Deep Learning Models on Neural Graphs（**arXiv 2026**）[[论文](https://arxiv.org/abs/2611.09650)]

- **[Weight Oracles]** `[权重读取]` `[安全审计]` Weight Oracles: Reading Neural Network Weights with Language Models（**arXiv 2026；NeurIPS 2026 NeuralArtifacts Workshop Spotlight**）[[论文](https://arxiv.org/abs/2610.07334)]

- **[Targeted Parameter Decomposition]** `[机制恢复]` `[定向重连]` Targeted Recovery of Weight-Space Mechanisms From Neural Networks（**ICML 2026 Mechanistic Interpretability Workshop**）[[论文](https://arxiv.org/abs/2607.13047)] [[代码](https://github.com/Antovigo/targeted-parameter-decomposition)] ![GitHub stars](https://img.shields.io/github/stars/Antovigo/targeted-parameter-decomposition.svg?logo=github&label=Stars)

- **[Weight Space as a Modality]** `[立场论文]` `[权重生成]` Position: Weight Space Should Be a First-Class Generative AI Modality（**ICML 2026**）[[论文](https://arxiv.org/abs/2605.18632)]

- **[AlphaEdit]** `[模型编辑]` `[知识保持]` AlphaEdit: Null-Space Constrained Knowledge Editing for Language Models（**ICLR 2025**）[[论文](https://arxiv.org/abs/2410.02355)] [[代码](https://github.com/jianghoucheng/AlphaEdit)] ![GitHub stars](https://img.shields.io/github/stars/jianghoucheng/AlphaEdit.svg?logo=github&label=Stars)

- **[Refusal Direction]** `[权重正交化]` `[行为编辑]` Refusal in Language Models Is Mediated by a Single Direction（**NeurIPS 2024**）[[论文](https://arxiv.org/abs/2406.11717)] [[代码](https://github.com/andyrdt/refusal_direction)] ![GitHub stars](https://img.shields.io/github/stars/andyrdt/refusal_direction.svg?logo=github&label=Stars)

- **[WISE]** `[终身编辑]` `[知识记忆]` WISE: Rethinking the Knowledge Memory for Lifelong Model Editing of Large Language Models（**NeurIPS 2024**）[[论文](https://arxiv.org/abs/2405.14768)] [[代码](https://github.com/zjunlp/EasyEdit)] ![GitHub stars](https://img.shields.io/github/stars/zjunlp/EasyEdit.svg?logo=github&label=Stars)

- **[Deep Weight Space Alignment]** `[权重对齐]` `[等变网络]` Equivariant Deep Weight Space Alignment（**ICML 2024**）[[论文](https://arxiv.org/abs/2310.13397)] [[代码](https://github.com/AvivNavon/deep-align)] ![GitHub stars](https://img.shields.io/github/stars/AvivNavon/deep-align.svg?logo=github&label=Stars)

- **[Neural Functional Transformers]** `[权重空间学习]` `[置换对称性]` Neural Functional Transformers（**NeurIPS 2023**）[[论文](https://papers.neurips.cc/paper_files/paper/2023/hash/f4757db82a02eea015670ecca605d5cc-Abstract-Conference.html)] [[代码](https://github.com/AllanYangZhou/nfn)] ![GitHub stars](https://img.shields.io/github/stars/AllanYangZhou/nfn.svg?logo=github&label=Stars)

- **[NFN]** `[权重空间学习]` `[置换等变]` Permutation Equivariant Neural Functionals（**NeurIPS 2023**）[[论文](https://arxiv.org/abs/2302.14040)] [[代码](https://github.com/AllanYangZhou/nfn)] ![GitHub stars](https://img.shields.io/github/stars/AllanYangZhou/nfn.svg?logo=github&label=Stars)

- **[DWSNets]** `[权重空间学习]` `[等变网络]` Equivariant Architectures for Learning in Deep Weight Spaces（**ICML 2023**）[[论文](https://arxiv.org/abs/2301.12780)] [[代码](https://github.com/AvivNavon/DWSNets)] ![GitHub stars](https://img.shields.io/github/stars/AvivNavon/DWSNets.svg?logo=github&label=Stars)

- **[Git Re-Basin]** `[权重对齐]` `[模型合并]` Git Re-Basin: Merging Models Modulo Permutation Symmetries（**ICLR 2023**）[[论文](https://arxiv.org/abs/2209.04836)] [[代码](https://github.com/samuela/git-re-basin)] ![GitHub stars](https://img.shields.io/github/stars/samuela/git-re-basin.svg?logo=github&label=Stars)

- **[Task Arithmetic]** `[任务向量]` `[模型合并]` Editing Models with Task Arithmetic（**ICLR 2023**）[[论文](https://arxiv.org/abs/2212.04089)] [[代码](https://github.com/mlfoundations/task_vectors)] ![GitHub stars](https://img.shields.io/github/stars/mlfoundations/task_vectors.svg?logo=github&label=Stars)

- **[MEMIT]** `[知识编辑]` `[批量编辑]` Mass-Editing Memory in a Transformer（**ICLR 2023**）[[论文](https://arxiv.org/abs/2210.07229)] [[代码](https://github.com/kmeng01/memit)] ![GitHub stars](https://img.shields.io/github/stars/kmeng01/memit.svg?logo=github&label=Stars)

- **[ROME]** `[知识编辑]` `[因果追踪]` Locating and Editing Factual Associations in GPT（**NeurIPS 2022**）[[论文](https://arxiv.org/abs/2202.05262)] [[代码](https://github.com/kmeng01/rome)] ![GitHub stars](https://img.shields.io/github/stars/kmeng01/rome.svg?logo=github&label=Stars)

- **[Transformer Circuits Framework]** `[机制可解释性]` `[权重读取]` A Mathematical Framework for Transformer Circuits（**Transformer Circuits Thread 2021**）[[文章](https://transformer-circuits.pub/2021/framework/index.html)]

- **[HyperNetworks]** `[超网络]` `[权重生成]` HyperNetworks（**ICLR 2017**）[[论文](https://research.google/pubs/hypernetworks-2/)]

### 快速权重与自修改网络

关注动态参数状态和自修改机制，区分在线临时记忆与持久能力安装。

- **[FWEM]** `[神经记忆]` `[长上下文]` Fast Weight External Memory（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2612.27029)] [[代码](https://github.com/sdkyuanpanda/FWEM)] ![GitHub stars](https://img.shields.io/github/stars/sdkyuanpanda/FWEM.svg?logo=github&label=Stars) · 经训练的写入头让 Qwen3.5-4B 仅凭前向计算，把移出上下文的文本写入 5240 万参数的外部 MLP，再经门控读回。上下文达 100 万 token 时显存仍为 12.4 GB，在 6 万 token 病历上优于无文档对照，但在短文档上与无文档时相近。写入、读取和门控模块需约 521 GPU 小时的梯度训练。

- **[SEAL]** `[自我编辑]` `[强化学习]` Self-Adapting Language Models（**NeurIPS 2025**）[[论文](https://arxiv.org/abs/2506.10943)] [[项目主页](https://jyopari.github.io/posts/seal)] [[代码](https://github.com/Continual-Intelligence/SEAL)] ![GitHub stars](https://img.shields.io/github/stars/Continual-Intelligence/SEAL.svg?logo=github&label=Stars)

- **[BaseRSI]** `[外部流程内化]` `[闭式回归]` BaseRSI: Recursive Self-Improvement of a Base Vision-Language Model via Training-Free Harness Internalization（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2611.24578)] [[代码](https://github.com/beita6969/BaseRSI)] ![GitHub stars](https://img.shields.io/github/stars/beita6969/BaseRSI.svg?logo=github&label=Stars) — ReGap/ReKey 通过回归及实测编辑强度，将激活差异写入选定神经元；应区分既定拟合规则与智能体自由构造编辑程序。

- **[AutoHebb]** `[赫布可塑性]` `[元学习]` AutoHebb: Self-Modifying Neural Networks that Zero-Shot Infer and Continually Learn（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2610.40757)] — 用元学习得到的固定权重控制局部赫布可塑性以实现在线学习；属于自修改基础机制，并非语言模型编写持久编辑程序。

- **[Learning to control fast-weight memories: An alternative to dynamic recurrent networks]** `[历史基础]` Learning to control fast-weight memories: An alternative to dynamic recurrent networks（**经典研究 1992**）[[论文](https://doi.org/10.1162/neco.1992.4.1.131)] — 早期 Fast Weight 控制器：一个网络在线编程另一个网络的临时权重。

- **[A 'self-referential' weight matrix]** `[历史基础]` A 'self-referential' weight matrix（**经典研究 1993**）[[论文](https://doi.org/10.1007/978-1-4471-2063-6_107)] — 提出读取并修改网络自身参数的早期自指机制。

- **[Using Fast Weights to Attend to the Recent Past]** `[历史基础]` Using Fast Weights to Attend to the Recent Past（**预印本 2016**）[[论文](https://arxiv.org/abs/1610.06258)] — 将快速权重用作短期联想记忆，不等同于持久能力安装。

- **[Linear Transformers Are Secretly Fast Weight Programmers]** `[历史基础]` Linear Transformers Are Secretly Fast Weight Programmers（**ICML 2021**）[[论文](https://arxiv.org/abs/2102.11174)] — 揭示线性注意力与快速权重编程的形式关系。

- **[A Modern Self-Referential Weight Matrix That Learns to Modify Itself]** `[历史基础]` A Modern Self-Referential Weight Matrix That Learns to Modify Itself（**ICML 2022**）[[论文](https://arxiv.org/abs/2202.05780)] — 探索运行时能修改自身参数状态的网络结构。

- **[Learning to (Learn at Test Time): RNNs with Expressive Hidden States]** `[历史基础]` Learning to (Learn at Test Time): RNNs with Expressive Hidden States（**ICML 2025，Spotlight**）[[论文](https://arxiv.org/abs/2407.04620)] — 把网络组件当作测试时动态更新的状态；应与持久编辑区分。

### 早期程序到权重编译与规则植入

追溯解析构造与符号规则转化为神经网络计算的历史路径。

- **[Neural networks and physical systems with emergent collective computational abilities]** `[历史基础]` Neural networks and physical systems with emergent collective computational abilities（**经典研究 1982**）[[论文](https://doi.org/10.1073/pnas.79.8.2554)] — Hopfield 网络展示由解析规则构造的联想记忆权重。

- **[Knowledge-based artificial neural networks]** `[历史基础]` Knowledge-based artificial neural networks（**经典研究 1994**）[[论文](https://doi.org/10.1016/0004-3702(94)90105-8)] — 先将命题规则编译进初始权重，再利用梯度优化完善。

- **[A neural compiler]** `[历史基础]` A neural compiler（**经典研究 1995**）[[论文](https://doi.org/10.1016/0304-3975(94)00200-3)] — 把高级程序编译成网络拓扑与参数。

### 跨领域迁移与权重变化解释

借鉴机器人与可解释性研究，支持程序跨模型复用和能力变化追踪。

- **[Optics as Code]** `[光学硬件]` `[编码智能体]` In Situ Training of Optical Neural Networks by Coding Agents（**arXiv 预印本 2026**）[[论文](https://arxiv.org/abs/2611.23875)] [[项目主页](https://ioguz.github.io/optics-as-code/)] · Claude Code 仅凭相机图像调节真实光学网络的相位掩模，不使用梯度，也不依赖标定模型。在三类 MNIST 数字上，仅有任务描述时准确率为 91.1%，加入先前会话的笔记后为 96.8%；免梯度基线约为 52%，经标定模型反向传播为 96.3%。它编程的是物理掩模而非数字权重，且只在一台小型装置上验证。

- **[Learning to Interpret Weight Differences in Language Models]** `[历史基础]` Learning to Interpret Weight Differences in Language Models（**ICLR 2026**）[[论文](https://arxiv.org/abs/2510.05092)] — 训练 Diff Interpretation Tuning 描述微调产生的权重变化，不是直接 WSP。

- **[Domain Arithmetic: One-Shot VLA Adaptation under Environmental Shifts]** `[历史基础]` Domain Arithmetic: One-Shot VLA Adaptation under Environmental Shifts（**ECCV 2026**）[[论文](https://arxiv.org/abs/2607.00666)] — 利用带子空间对齐的权重向量算术实现 VLA 领域适应。

- **[Robotic Policy Adaptation via Weight-Space Meta-Learning]** `[历史基础]` Robotic Policy Adaptation via Weight-Space Meta-Learning（**预印本 2026**）[[论文](https://arxiv.org/abs/2606.07217)] — 学习型元网络为机器人策略生成适应性权重。
<!-- AUTO:END related -->

<a id="resources"></a>
## 🧰 资源与工具

<!-- AUTO:START resources -->
- **[WeightCode]** 可执行程序、复现脚本和一个智能体技能（agent skill）。[[代码](https://github.com/Gen-Verse/Weight-Intelligence)] ![GitHub stars](https://img.shields.io/github/stars/Gen-Verse/Weight-Intelligence.svg?logo=github&label=Stars)

- **[Weights-Only Replication]** 对 MIT WSP 部分权重读取实验的独立复现，包含缩减上下文的对照实验。[[代码](https://github.com/jhpark94/weights-only-replication)] ![GitHub stars](https://img.shields.io/github/stars/jhpark94/weights-only-replication.svg?logo=github&label=Stars)

- **[MIT WSP Logs]** *Sparks of Weight-Space Programming* 的一手实验记录。[[代码](https://github.com/RikiyaT/lm_understand-logs)] ![GitHub stars](https://img.shields.io/github/stars/RikiyaT/lm_understand-logs.svg?logo=github&label=Stars)

- **[Edited Qwen3.5-0.8B]** *Sparks* 中数学推理死循环修复实验发布的检查点，模型卡附有独立的基准重测结果。[[模型](https://huggingface.co/RikiyaT/Qwen3.5-0.8B-weight-space-programming)]

- **[WSP-Scope]** 系统性评测的代码与实验。[[代码](https://github.com/WSP-Scope/WSP-Scope-Project)] ![GitHub stars](https://img.shields.io/github/stars/WSP-Scope/WSP-Scope-Project.svg?logo=github&label=Stars)

- **[wsp-kit]** 用于有界编辑的独立工具包；并非同行评审论文。[[代码](https://github.com/AuremHQ/weight-space-programming)] ![GitHub stars](https://img.shields.io/github/stars/AuremHQ/weight-space-programming.svg?logo=github&label=Stars)

- **[wsp-turkish-audit]** 土耳其语编码器与大模型（110M-3.09B）上无梯度权重编辑的独立对照评测，包含同范数安慰剂与 LoRA/全量微调基线；并非同行评审论文。[[代码](https://github.com/Mohammed-Darrige/wsp-turkish-audit)] ![GitHub stars](https://img.shields.io/github/stars/Mohammed-Darrige/wsp-turkish-audit.svg?logo=github&label=Stars)
<!-- AUTO:END resources -->

### 相关文献列表

- **[Awesome Weight Editing]** 汇集知识编辑、激活引导、任务向量与合并、遗忘及 WSP 五类权重修改研究，提供中英文目录及 arXiv 动态。[[项目](https://github.com/vicfei/awesome-weight-editing)]

<a id="scope"></a>
## 🎯 收录范围

- **直接 WSP：** 通过推理智能体或可执行程序进行的权重读取、构建、编辑、能力植入、程序复用、评测与验证。
- **相关方法：** 神经程序编译、学习型权重生成器、模型编辑、权重合并和权重空间表征学习——前提是它们有助于阐明重要机制或提供对比。
- **权重相关研究系列：** 权重几何、表征、生成、结构化操作与持续能力保护等方向，只要能为未来的权重编程提供具体、可检验的启发。
- **通常不收录：** 与可编程权重没有明确联系的通用 PEFT 和纯梯度适应方法。

<a id="inclusion-rules"></a>
## ✅ 收录规则

- 优先收录原始研究论文、作者一手的预印本与项目主页，以及官方代码仓库。
- 明确区分同行评审论文、预印本、未发表手稿和技术博客。
- 收录有实质贡献的新方法、评测、基准和有实证支撑的结果；缺乏已完成实验的纯猜想方案不进入主体文献目录。
- 使用简洁的方法 / 任务标签，不重复整个领域的名称。
- 仅在确实存在时提供 `[论文]`、`[预印本]`、`[代码]` 等一手来源链接；只为可识别的 GitHub 仓库显示 star 徽章。
- 将密切相关的基础工作与直接 WSP 分开列出，避免重复引用。
- **从这里开始**只重点推荐具有明确方法贡献和可靠任务对照、能力保持检验、失败对照或可复核证据的研究；完整目录收录不等于推荐。

<a id="contributing"></a>
## 🤝 参与贡献

欢迎补充和勘误。请提交 [Issue](https://github.com/Boom5426/Awesome-Weight-Space-Programming/issues/new/choose)（推荐表单会提示所需信息）或 [Pull Request](https://github.com/Boom5426/Awesome-Weight-Space-Programming/pulls)，并附上完整标题、论文一手链接、首次公开日期、发表状态、已核实的代码 / 项目链接，以及一段简短的相关性说明。

<a id="star-history"></a>
## ⭐ Star 历史

<p align="center">
  <a href="https://star-history.com/#Boom5426/Awesome-Weight-Space-Programming&Date">
    <img src="https://api.star-history.com/svg?repos=Boom5426/Awesome-Weight-Space-Programming&type=Date" alt="Star History Chart" />
  </a>
</p>


---

## MITNC-1.0 许可范围

本仓库中由 Bo Li（GitHub: `Boom5426`）创作、且由其拥有相应版权并有权授权的原创内容，适用 [MITNC-1.0](LICENSE)。此许可不覆盖上游或第三方代码、论文、数据集、图表、图片、社区贡献及共同作者拥有的内容；这些材料继续遵循各自适用的许可和版权声明。
