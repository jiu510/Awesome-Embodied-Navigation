# Awesome Embodied Navigation

[English](README.md) · **简体中文** · [实验指南](GUIDE.md) · [完整题名与数据](catalog.csv) · [参与维护](CONTRIBUTING.md)

机器人进入一间有两把椅子的房间，找到哪一把才算成功？目标给法不同，搜索策略、停止条件和成功率的含义也会改变。

![同一房间的三种任务，分别要求找到任意一把椅子、指定的蓝椅或拍摄参考图的位置。](goals.svg)

*原创示意图。橙色标出合格目标，青绿色表示一条可能的路线。图中 ImageNav 指到达参考视点。[Habitat 2023 的 ImageNav 赛道](https://aihabitat.org/challenge/2023/)要求找到照片里的具体物体。*

## 从问题选读

| 想解决的问题 | 推荐阅读顺序 | 可做的对照 |
|---|---|---|
| 下一个门口怎么选？ | [目标导航](#目标导航) · SemExp、PONI、VLFM | 固定地图和局部控制器，只换前沿选择方法。 |
| 找到的是照片里那把椅子吗？ | [图像目标](#图像目标) · InstanceImageNav、IEVE | 加入相似干扰物，记录认错实例导致的误停。 |
| 预测未来能让决策更好吗？ | [世界模型](#世界模型) · NWM、NavMorph、PiJEPA | 固定预算，对比是否用想象的未来给同一组候选排序。 |
| 为什么按指令走对了路却没到终点？ | [语言导航](#语言导航) · R2R、VLN-CE、DUET 与[机器人控制](#机器人控制) | 把路线选择、局部跟踪和碰撞分开统计。 |

**快速跳转** · [多目标与多模态](#多目标与多模态) · [基准与评测](#基准与评测) · [离线工具](#离线工具)

## 论文索引

精选 2018 至 2026 年的 28 项工作。点击简称打开论文或作者项目页，[CSV](catalog.csv) 提供完整题名和中英双语笔记。年份按会议举办年份记录，研讨会和 arXiv 文稿单独标注。仓库链接仅指向相关实现或基准，不保证权重完整，也不代表已复现实验。

## 目标导航

| 论文 | 出处 | 阅读重点 | 资源 |
|---|---|---|---|
| [CogNav](https://openaccess.thecvf.com/content/ICCV2025/papers/Cao_CogNav_Cognitive_Process_Modeling_for_Object_Goal_Navigation_with_LLMs_ICCV_2025_paper.pdf) | ICCV 2025 | 按搜索状态选择下一个地标，关注语言模型在什么条件下改变选择。 | [仓库](https://github.com/yhanCao/CogNav_ObjNav) |
| [VLFM](https://arxiv.org/abs/2312.03275) | ICRA 2024 | 把图文相似度投影到价值地图，用它给探索前沿排序。可与最近前沿对照。 | [仓库](https://github.com/rai-opensource/vlfm) |
| [ESC](https://proceedings.mlr.press/v202/zhou23r.html) | ICML 2023 | 把房间和物体共现先验作为软约束，考察目标出现在非常规房间时的决策。 | [官网](https://sites.google.com/ucsc.edu/escnav/home) |
| [CoW](https://openaccess.thecvf.com/content/CVPR2023/papers/Gadre_CoWs_on_Pasture_Baselines_and_Benchmarks_for_Language-Driven_Zero-Shot_Object_CVPR_2023_paper.pdf) | CVPR 2023 | 拆开文本定位与空间探索，用 PASTURE 检查不同描述对搜索的影响。 | [仓库](https://github.com/real-stanford/cow) |
| [ZSON](https://proceedings.neurips.cc/paper_files/paper/2022/hash/d0b8f0c8f79d3a621af945cafb669f4b-Abstract-Conference.html) | NeurIPS 2022 | 用图像目标训练，测试时换成文本嵌入。区分省去了哪类标注。 | [仓库](https://github.com/gunagg/zson) |
| [PONI](https://openaccess.thecvf.com/content/CVPR2022/papers/Ramakrishnan_PONI_Potential_Functions_for_ObjectGoal_Navigation_With_Interaction-Free_Learning_CVPR_2022_paper.pdf) | CVPR 2022 | 从局部地图学习前沿势函数，比较探索未知空间和接近目标两种收益。 | [仓库](https://github.com/srama2512/PONI) |
| [SemExp](https://proceedings.neurips.cc/paper/2020/hash/2c75cf2681788adaca63aa95ae028b22-Abstract.html) | NeurIPS 2020 | 先建语义地图、选远程子目标，再局部规划。修改策略前先排查地图误差。 | [仓库](https://github.com/devendrachaplot/Object-Goal-Navigation) |

## 图像目标

| 论文 | 出处 | 阅读重点 | 资源 |
|---|---|---|---|
| [GeniNav](https://openaccess.thecvf.com/content/CVPR2026/papers/Chen_GeniNav_Generative_Model_Driven_Image-Goal_Navigation_via_Imagination-Guided_Consistency_Flow_CVPR_2026_paper.pdf) | CVPR 2026 | 考察想象的视觉信息如何引导连续轨迹生成，使机器人接近目标视角。 | — |
| [IEVE](https://openaccess.thecvf.com/content/CVPR2024/papers/Lei_Instance-aware_Exploration-Verification-Exploitation_for_Instance_ImageGoal_Navigation_CVPR_2024_paper.pdf) | CVPR 2024 | 将候选发现与实例核验分开，重点观察同一房间内两个相似物体的误匹配。 | [仓库](https://github.com/XiaohanLei/IEVE) |
| [InstanceImageNav](https://openaccess.thecvf.com/content/ICCV2023/papers/Krantz_Navigating_to_Objects_Specified_by_Images_ICCV_2023_paper.pdf) | ICCV 2023 | 目标照片指定具体实例。走到同类的另一件物体旁仍可能失败。 | [官网](https://aihabitat.org/challenge/2023/) |
| [SLING](https://proceedings.mlr.press/v205/wasserman23a.html) | CoRL 2022 | 从探索切换到几何匹配，完成最后一段接近。重点检查切换时机。 | [仓库](https://github.com/Jbwasse2/SLING) |

## 语言导航

| 论文 | 出处 | 阅读重点 | 资源 |
|---|---|---|---|
| [IVLN](https://openaccess.thecvf.com/content/CVPR2023/papers/Krantz_Iterative_Vision-and-Language_Navigation_CVPR_2023_paper.pdf) | CVPR 2023 | 在连续指令间保留环境信息，复现时记录记忆清空的时机。 | [仓库](https://github.com/jacobkrantz/IVLN-CE) |
| [DUET](https://openaccess.thecvf.com/content/CVPR2022/papers/Chen_Think_Global_Act_Local_Dual-Scale_Graph_Transformer_for_Vision-and-Language_Navigation_CVPR_2022_paper.pdf) | CVPR 2022 | 融合全局拓扑推理与局部观测，观察错过路口后的回退行为。 | [仓库](https://github.com/cshizhe/VLN-DUET) |
| [VLN-CE](https://jacobkrantz.github.io/vlnce/) | ECCV 2020 | 在连续空间中执行指令，路线选择正确后仍要处理局部避障。 | [仓库](https://github.com/jacobkrantz/VLN-CE) |
| [R2R](https://openaccess.thecvf.com/content_cvpr_2018/papers/Anderson_Vision-and-Language_Navigation_Interpreting_CVPR_2018_paper.pdf) | CVPR 2018 | 沿全景视点图执行自然语言指令，适合入门图上导航。 | [仓库](https://github.com/peteanderson80/Matterport3DSimulator/blob/master/tasks/R2R/README.md) |

## 世界模型

| 论文 | 出处 | 阅读重点 | 资源 |
|---|---|---|---|
| [PiJEPA](https://openaccess.thecvf.com/content/CVPR2026W/WDFM-EAI/papers/Chahe_Policy-Guided_World_Model_Planning_for_Language-Conditioned_Visual_Navigation_CVPRW_2026_paper.pdf) | CVPR Workshops 2026 | 以策略候选初始化潜空间规划器，统计每步决策额外需要多少次推演。 | [仓库](https://github.com/AmirhoseinCh/PiJEPA) |
| [NavMorph](https://openaccess.thecvf.com/content/ICCV2025/papers/Yao_NavMorph_A_Self-Evolving_World_Model_for_Vision-and-Language_Navigation_in_Continuous_ICCV_2025_paper.pdf) | ICCV 2025 | 在连续视觉语言导航中预测隐状态变化，单独检验导航时适应环境的作用。 | [仓库](https://github.com/Feliciaxyao/NavMorph) |
| [NWM](https://openaccess.thecvf.com/content/CVPR2025/papers/Bar_Navigation_World_Models_CVPR_2025_paper.pdf) | CVPR 2025 | 给定动作预测未来视图。固定观测历史，比较两条候选动作序列。 | [仓库](https://github.com/facebookresearch/nwm) |

## 机器人控制

| 论文 | 出处 | 阅读重点 | 资源 |
|---|---|---|---|
| [NoMaD](https://arxiv.org/abs/2310.07896) | ICRA 2024 | 用目标掩码在探索与目标条件导航之间切换，观察扩散策略采样的轨迹。 | [仓库](https://github.com/robodhruv/visualnav-transformer) |
| [ViNT](https://proceedings.mlr.press/v229/shah23a.html) | CoRL 2023 | 结合近期观测和目标图像预测航点，关注底层控制器如何跟踪。 | [仓库](https://github.com/robodhruv/visualnav-transformer) |
| [DD-PPO](https://arxiv.org/abs/1911.00357) | ICLR 2020 | 用坐标目标理解分布式强化学习，比较前先记录定位假设。 | [仓库](https://github.com/facebookresearch/habitat-lab) |

## 多目标与多模态

| 论文 | 出处 | 阅读重点 | 资源 |
|---|---|---|---|
| [OctoNav](https://openaccess.thecvf.com/content/CVPR2026/papers/Gao_OctoNav_Towards_Generalist_Embodied_Navigation_CVPR_2026_paper.pdf) | CVPR 2026 | 对照 OctoNav-Bench 各任务的输入，检查哪些目标形式共用动作接口。 | [仓库](https://github.com/buaa-colalab/OctoNav-R1) |
| [UniGoal](https://openaccess.thecvf.com/content/CVPR2025/papers/Yin_UniGoal_Towards_Universal_Zero-shot_Goal-oriented_Navigation_CVPR_2025_paper.pdf) | CVPR 2025 | 在同一框架内比较类别、实例图像和文本目标，分别核对成功条件。 | [仓库](https://github.com/bagh2178/UniGoal) |
| [GOAT-Bench](https://openaccess.thecvf.com/content/CVPR2024/papers/Khanna_GOAT-Bench_A_Benchmark_for_Multi-Modal_Lifelong_Navigation_CVPR_2024_paper.pdf) | CVPR 2024 | 在同一场景内依次搜索多模态目标，比较首次探索和再次到访。 | [官网](https://mukulkhanna.github.io/goat-bench/) |

## 基准与评测

| 论文 | 出处 | 阅读重点 | 资源 |
|---|---|---|---|
| [HM3D-Semantics](https://openaccess.thecvf.com/content/CVPR2023/papers/Yadav_Habitat-Matterport_3D_Semantics_Dataset_CVPR_2023_paper.pdf) | CVPR 2023 | 生成找物任务前，将语义标注与对应场景版本配对。 | [官网](https://aihabitat.org/datasets/hm3d/) |
| [Habitat](https://openaccess.thecvf.com/content_ICCV_2019/papers/Savva_Habitat_A_Platform_for_Embodied_AI_Research_ICCV_2019_paper.pdf) | ICCV 2019 | 分清渲染与物理仿真、任务逻辑、回合采样和指标计算各自所在的层次。 | [仓库](https://github.com/facebookresearch/habitat-sim) |
| [ObjectNav Revisited](https://arxiv.org/abs/2006.13171) | arXiv 2020 | 明确哪些实例合格，以及机器人可以在哪里有效停止。 | — |
| [SPL](https://arxiv.org/abs/1807.06757) | arXiv 2018 | 以路径效率给成功回合加权，失败回合也计入分母。 | — |

## 离线工具

下载并解压仓库，或用 Git 克隆。进入项目根目录后运行以下命令，需要 Python 3.9 或更高版本，只用标准库。

```powershell
python nav.py find --task ObjectNav --since 2024 --zh
python nav.py find "前沿" --zh
python nav.py score demo.csv
python nav.py check
python -m unittest -v
```

[模拟示例](demo.csv)应输出 `episodes=3  SR=0.6667  SPL=0.5000`。手算过程和实验记录模板见[实验指南](GUIDE.md)。离线检查只验证本地数据格式与重复项。

## 收录与许可

优先收录可追溯原始来源、能帮助理解评测差异或复用实验的导航研究。阅读建议和实验设想供研究参考。引用时请注明原论文。本项目原创内容使用 [MIT 许可证](LICENSE)，外部论文、代码、数据和权重遵循各自的许可。
