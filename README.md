# Awesome Embodied Navigation

**English** · [简体中文](README.zh-CN.md) · [Experiment guide](GUIDE.md) · [Full titles & data](catalog.csv) · [Contribute](CONTRIBUTING.md)

A robot enters a room with two chairs. Which one counts? The goal specification changes the search strategy, the stopping rule and the meaning of a successful run.

![One room, three tasks. The robot can approach either chair, must identify one blue chair, or must reach a camera position.](goals.svg)

*Original schematic. Orange marks eligible targets, teal shows one possible route. ImageNav here means a reference viewpoint. The [Habitat 2023 ImageNav track](https://aihabitat.org/challenge/2023/) instead specifies an object instance.*

## Where to start

| Your question | Reading path | Controlled comparison |
|---|---|---|
| Which doorway should I explore? | [ObjectNav](#objectnav) · SemExp, PONI, VLFM | Keep the map and local controller fixed. Change only frontier selection. |
| Did I find the right chair? | [Visual goals](#visual-goals) · InstanceImageNav, IEVE | Test with and without a similar distractor. Record false stops. |
| Can predictions improve a decision? | [World models](#world-models) · NWM, NavMorph, PiJEPA | Compare candidate ranking with and without imagined futures under a fixed budget. |
| Why did an instruction fail on a robot? | [Language](#language) · R2R, VLN-CE, DUET and [control](#control) | Separate route selection from local tracking and collisions. |

**Browse** · [Multiple goals](#multiple-goals) · [Benchmarks](#benchmarks) · [Try the tools](#tools)

## Reading list

28 selected works from 2018–2026. A short name opens the paper or its project page. The [CSV](catalog.csv) includes the full titles and both languages. Years refer to conference editions. Workshop and arXiv entries are marked separately. A repository link does not imply that all weights are available or that we reproduced the results.

## ObjectNav

| Work | Venue | What to look for | Resource |
|---|---|---|---|
| [CogNav](https://openaccess.thecvf.com/content/ICCV2025/papers/Cao_CogNav_Cognitive_Process_Modeling_for_Object_Goal_Navigation_with_LLMs_ICCV_2025_paper.pdf) | ICCV 2025 | Use the search state to decide which landmark to pursue next. Inspect when the language model changes its choice. | [Repo](https://github.com/yhanCao/CogNav_ObjNav) |
| [VLFM](https://arxiv.org/abs/2312.03275) | ICRA 2024 | Project image–text similarity onto a value map to rank frontiers. Compare the selected frontier with the nearest one. | [Repo](https://github.com/rai-opensource/vlfm) |
| [ESC](https://proceedings.mlr.press/v202/zhou23r.html) | ICML 2023 | Use room and object priors as soft constraints. Ask what happens when a target is in an unusual room. | [Page](https://sites.google.com/ucsc.edu/escnav/home) |
| [CoW](https://openaccess.thecvf.com/content/CVPR2023/papers/Gadre_CoWs_on_Pasture_Baselines_and_Benchmarks_for_Language-Driven_Zero-Shot_Object_CVPR_2023_paper.pdf) | CVPR 2023 | Separate text-based localization from exploration. PASTURE tests how object descriptions affect search. | [Repo](https://github.com/real-stanford/cow) |
| [ZSON](https://proceedings.neurips.cc/paper_files/paper/2022/hash/d0b8f0c8f79d3a621af945cafb669f4b-Abstract-Conference.html) | NeurIPS 2022 | Train on image goals and substitute a text embedding at test time. Check which supervision disappears. | [Repo](https://github.com/gunagg/zson) |
| [PONI](https://openaccess.thecvf.com/content/CVPR2022/papers/Ramakrishnan_PONI_Potential_Functions_for_ObjectGoal_Navigation_With_Interaction-Free_Learning_CVPR_2022_paper.pdf) | CVPR 2022 | Learn frontier potentials from partial maps. Compare the utility of exploring space with proximity to the goal. | [Repo](https://github.com/srama2512/PONI) |
| [SemExp](https://proceedings.neurips.cc/paper/2020/hash/2c75cf2681788adaca63aa95ae028b22-Abstract.html) | NeurIPS 2020 | Build a semantic map and choose a long-range goal before local planning. Inspect map errors before changing the policy. | [Repo](https://github.com/devendrachaplot/Object-Goal-Navigation) |

## Visual goals

| Work | Venue | What to look for | Resource |
|---|---|---|---|
| [GeniNav](https://openaccess.thecvf.com/content/CVPR2026/papers/Chen_GeniNav_Generative_Model_Driven_Image-Goal_Navigation_via_Imagination-Guided_Consistency_Flow_CVPR_2026_paper.pdf) | CVPR 2026 | Study how imagined visual information guides continuous trajectory generation toward a goal view. | — |
| [IEVE](https://openaccess.thecvf.com/content/CVPR2024/papers/Lei_Instance-aware_Exploration-Verification-Exploitation_for_Instance_ImageGoal_Navigation_CVPR_2024_paper.pdf) | CVPR 2024 | Separate candidate discovery from verification. Test with two similar objects in the same room. | [Repo](https://github.com/XiaohanLei/IEVE) |
| [InstanceImageNav](https://openaccess.thecvf.com/content/ICCV2023/papers/Krantz_Navigating_to_Objects_Specified_by_Images_ICCV_2023_paper.pdf) | ICCV 2023 | The photo specifies an individual object. Reaching another object of the same class can fail. | [Page](https://aihabitat.org/challenge/2023/) |
| [SLING](https://proceedings.mlr.press/v205/wasserman23a.html) | CoRL 2022 | Switch from exploration to geometric matching for the final approach. Inspect the trigger for this switch. | [Repo](https://github.com/Jbwasse2/SLING) |

## Language

| Work | Venue | What to look for | Resource |
|---|---|---|---|
| [IVLN](https://openaccess.thecvf.com/content/CVPR2023/papers/Krantz_Iterative_Vision-and-Language_Navigation_CVPR_2023_paper.pdf) | CVPR 2023 | Retain information across instructions in a persistent environment. Record when memory resets. | [Repo](https://github.com/jacobkrantz/IVLN-CE) |
| [DUET](https://openaccess.thecvf.com/content/CVPR2022/papers/Chen_Think_Global_Act_Local_Dual-Scale_Graph_Transformer_for_Vision-and-Language_Navigation_CVPR_2022_paper.pdf) | CVPR 2022 | Fuse global graph reasoning with local observations. Inspect backtracking at a missed turn. | [Repo](https://github.com/cshizhe/VLN-DUET) |
| [VLN-CE](https://jacobkrantz.github.io/vlnce/) | ECCV 2020 | Execute instructions in continuous space. A valid route still requires collision-free local motion. | [Repo](https://github.com/jacobkrantz/VLN-CE) |
| [R2R](https://openaccess.thecvf.com/content_cvpr_2018/papers/Anderson_Vision-and-Language_Navigation_Interpreting_CVPR_2018_paper.pdf) | CVPR 2018 | Follow natural-language instructions between panoramic viewpoints on a graph. Start here for the task definition. | [Repo](https://github.com/peteanderson80/Matterport3DSimulator/blob/master/tasks/R2R/README.md) |

## World models

| Work | Venue | What to look for | Resource |
|---|---|---|---|
| [PiJEPA](https://openaccess.thecvf.com/content/CVPR2026W/WDFM-EAI/papers/Chahe_Policy-Guided_World_Model_Planning_for_Language-Conditioned_Visual_Navigation_CVPRW_2026_paper.pdf) | CVPR Workshops 2026 | Start a latent-space planner from policy proposals. Check how many extra rollouts each decision needs. | [Repo](https://github.com/AmirhoseinCh/PiJEPA) |
| [NavMorph](https://openaccess.thecvf.com/content/ICCV2025/papers/Yao_NavMorph_A_Self-Evolving_World_Model_for_Vision-and-Language_Navigation_in_Continuous_ICCV_2025_paper.pdf) | ICCV 2025 | Model latent dynamics for continuous VLN. Isolate the effect of adapting the model during navigation. | [Repo](https://github.com/Feliciaxyao/NavMorph) |
| [NWM](https://openaccess.thecvf.com/content/CVPR2025/papers/Bar_Navigation_World_Models_CVPR_2025_paper.pdf) | CVPR 2025 | Condition future views on motion. Compare two candidate actions from exactly the same observation history. | [Repo](https://github.com/facebookresearch/nwm) |

## Control

| Work | Venue | What to look for | Resource |
|---|---|---|---|
| [NoMaD](https://arxiv.org/abs/2310.07896) | ICRA 2024 | Mask the goal to switch between exploration and goal conditioning in a diffusion policy. | [Repo](https://github.com/robodhruv/visualnav-transformer) |
| [ViNT](https://proceedings.mlr.press/v229/shah23a.html) | CoRL 2023 | Use recent visual context and a goal image to predict waypoints. Check how a controller tracks them. | [Repo](https://github.com/robodhruv/visualnav-transformer) |
| [DD-PPO](https://arxiv.org/abs/1911.00357) | ICLR 2020 | Study distributed reinforcement learning with a coordinate goal. Record localization assumptions before comparing agents. | [Repo](https://github.com/facebookresearch/habitat-lab) |

## Multiple goals

| Work | Venue | What to look for | Resource |
|---|---|---|---|
| [OctoNav](https://openaccess.thecvf.com/content/CVPR2026/papers/Gao_OctoNav_Towards_Generalist_Embodied_Navigation_CVPR_2026_paper.pdf) | CVPR 2026 | Compare task interfaces in OctoNav-Bench. Check which goal formats share an action interface. | [Repo](https://github.com/buaa-colalab/OctoNav-R1) |
| [UniGoal](https://openaccess.thecvf.com/content/CVPR2025/papers/Yin_UniGoal_Towards_Universal_Zero-shot_Goal-oriented_Navigation_CVPR_2025_paper.pdf) | CVPR 2025 | Compare object, instance-image and text goals under one framework. Keep separate success criteria. | [Repo](https://github.com/bagh2178/UniGoal) |
| [GOAT-Bench](https://openaccess.thecvf.com/content/CVPR2024/papers/Khanna_GOAT-Bench_A_Benchmark_for_Multi-Modal_Lifelong_Navigation_CVPR_2024_paper.pdf) | CVPR 2024 | Follow a sequence of multimodal goals in one scene. Compare the first search with a later revisit. | [Page](https://mukulkhanna.github.io/goat-bench/) |

## Benchmarks

| Work | Venue | What to look for | Resource |
|---|---|---|---|
| [HM3D-Semantics](https://openaccess.thecvf.com/content/CVPR2023/papers/Yadav_Habitat-Matterport_3D_Semantics_Dataset_CVPR_2023_paper.pdf) | CVPR 2023 | Match semantic annotations to the correct scan version before generating object episodes. | [Page](https://aihabitat.org/datasets/hm3d/) |
| [Habitat](https://openaccess.thecvf.com/content_ICCV_2019/papers/Savva_Habitat_A_Platform_for_Embodied_AI_Research_ICCV_2019_paper.pdf) | ICCV 2019 | Separate rendering and physics from task logic, episode sampling and evaluation. | [Repo](https://github.com/facebookresearch/habitat-sim) |
| [ObjectNav Revisited](https://arxiv.org/abs/2006.13171) | arXiv 2020 | Specify which instances count and where a valid stop can occur. | — |
| [SPL](https://arxiv.org/abs/1807.06757) | arXiv 2018 | Weight each successful episode by path efficiency. Failed episodes still count in the denominator. | — |

## Tools

Download and unzip the repository or clone it. In its root, run these commands with Python 3.9+ and the standard library.

```sh
python nav.py find --task ObjectNav --since 2024
python nav.py find "latent"
python nav.py score demo.csv
python nav.py check
python -m unittest -v
```

The [synthetic example](demo.csv) prints `episodes=3  SR=0.6667  SPL=0.5000`. See the [worked calculation and protocol checklist](GUIDE.md). The checker validates local records, not remote availability.

## Scope and license

We prioritize navigation papers with traceable sources, reusable benchmarks and distinctions that affect evaluation. These are reading notes and testable ideas. Cite the original works when using them. [MIT](LICENSE) covers the original material here. External code, data, papers and weights retain their own terms.
