# From a paper to a comparable run · 从论文到可比实验

[English index](README.md) · [中文索引](README.zh-CN.md) · [Toy episodes](demo.csv)

## 1. Pick the environment · 选环境

| Resource | Use it for | 需要核对的内容 |
|---|---|---|
| [Habitat-Sim](https://github.com/facebookresearch/habitat-sim) | Render sensors and simulate motion in 3D scenes. | 相机高度、视场角、碰撞体和可通行区域。 |
| [Habitat-Lab](https://github.com/facebookresearch/habitat-lab) · [Datasets](https://github.com/facebookresearch/habitat-lab/blob/main/DATASETS.md) | Load episodes, configure tasks and run evaluators. | 场景、回合文件和配置路径能否对应，记录版本及提交号。 |
| [HM3D](https://aihabitat.org/datasets/hm3d/) | Obtain scene reconstructions and check access terms. | 场景网格、语义标注、目标回合是三类资源，下载前分别核对。 |
| [RoboTHOR](https://ai2thor.allenai.org/robothor/documentation/) | Inspect a different simulator and its action interface. | 切换平台后重新核对动作、碰撞和成功条件。 |
| [R2R](https://github.com/peteanderson80/Matterport3DSimulator/blob/master/tasks/R2R/README.md) · [VLN-CE](https://jacobkrantz.github.io/vlnce/) | Compare graph navigation with continuous-space execution. | 相同指令在图上移动与连续空间执行时，动作和路径代价可能不同。 |

For ObjectNav, first run one known episode through the official evaluator. Inspect its start pose, target category, valid viewpoints and STOP decision. Save the episode ID and final distance. Use identical episodes for the two methods.

做 ObjectNav 时，先用官方评测器跑通一个回合，检查初始位姿、目标类别、合格视点和停止动作。保存回合编号和终点距离，再让两种方法跑同一批回合。

**Example protocol.** In [Habitat ObjectNav 2023](https://aihabitat.org/challenge/2023/), the agent must stop within 1 m of a target instance by Euclidean distance. An oracle must be able to see it from there by turning or changing camera pitch. This rule belongs to that track and year.

**协议示例。** Habitat 2023 的 ObjectNav 要求机器人主动停止，与任一合格实例的欧氏距离在 1 米以内，且评测器能从停止位置通过转身或调整俯仰看到目标。换赛道或年份时重新查规则。当前画面没有目标，并不一定意味着失败。

## 2. Audit the numbers · 检查指标

For each episode, let $S_i$ be the benchmark success flag, $L_i$ the reference shortest distance and $P_i$ the path length actually traveled. Both metrics are higher-is-better. Use consistent units and the evaluator's own goal set. See [Anderson et al.](https://arxiv.org/abs/1807.06757) and the [Habitat SPL implementation notes](https://aihabitat.org/docs/habitat-lab/habitat.tasks.nav.nav.SPL.html).

$S_i$ 是官方评测器给出的成功标记，$L_i$ 是参考最短距离，$P_i$ 是实际路径长度。成功率 SR 和按路径长度加权的成功率 SPL 均越大越好。SPL 先给每个回合计分，再取平均。

$$
\mathrm{SR}=\frac{1}{N}\sum_{i=1}^{N} S_i, \qquad
\mathrm{SPL}=\frac{1}{N}\sum_{i=1}^{N} S_i\frac{L_i}{\max(L_i,P_i)}
$$

| Synthetic episode · 模拟回合 | Success | Shortest (m) | Traveled (m) | SPL contribution |
|---|---:|---:|---:|---:|
| direct · 直达 | 1 | 4 | 4 | 1 |
| detour · 绕行 | 1 | 3 | 6 | 0.5 |
| timeout · 超时 | 0 | 5 | 12 | 0 |

**Run** `python nav.py score demo.csv`. SR = 2/3 and SPL = (1 + 0.5 + 0)/3 = 0.5. A failure contributes zero but still counts as an episode. A path shorter than the reference earns at most 1.

**输入约定** · CSV 表头见 [demo.csv](demo.csv)。每行代表一个回合，编号唯一，成功标记为 0 或 1。距离单位为米，数值有限。工具要求最短距离大于零、实际里程非负。对起点已在目标区的零距离样本，请使用基准自身的处理规则，不要静默删除。工具不根据终点距离推测成功。

The script requires a unique episode ID, binary success, finite positive reference length and finite nonnegative traveled length. Zero-distance starts require a benchmark-specific convention. The script rejects them explicitly and never infers success from distance alone.

## 3. Design a small ablation · 一项可检验的对照实验

**Question** · Can predicted views reduce wrong turns when two frontiers look equally promising? This is a proposed test. No results are claimed.

**假设** · 找椅子时，如果两个门口当前的语义得分很接近，用未来视图给候选重新排序，可能减少进入错误房间后的折返。

| Group | Decision rule | 要隔离的因素 |
|---|---|---|
| A | Select the nearest reachable frontier. | 纯几何基线。 |
| B | Rank the same candidates by current visual relevance. | 语义信息的增益。 |
| C | Re-rank B’s candidates with predicted future observations. | 预测信息是否有额外收益。 |
| D | Spend a similar compute budget on extra current-view scoring without prediction. | 额外计算量本身的影响。 |

Use identical RGB-D frames at reset, pose assumptions, mapping, detector, motion primitives, controller, STOP rule and step budget. Allow observations to diverge after different actions. Freeze the number of candidates and rollout horizon before evaluation. Report paired changes in SR and SPL, median decision latency and false stops by scene. If C only beats A, the evidence does not isolate the value of prediction.

保持初始观测、位姿来源、地图、检测器、运动原语、控制器、停止条件和步数上限一致。动作不同之后允许观测分叉。预先固定候选数量和预测步长，逐场景报告配对的 SR、SPL 差值、决策耗时中位数和误停次数。若 C 只优于 A，仍无法区分语义信息与未来预测的贡献。

### Copy into the run log · 实验记录模板

| Record | What to save |
|---|---|
| Identity · 标识 | Method, commit, checkpoint, config, seed |
| Episodes · 回合 | Dataset release, split, scene and episode IDs, exclusions |
| Sensors · 传感器 | RGB / depth, camera pose, field of view, odometry or oracle pose |
| Motion · 运动 | Agent radius, step size, turn angle, collision behavior, step limit |
| Evaluation · 评测 | Evaluator version, valid targets, distance convention, STOP rule |
| Costs · 开销 | Device, batch size, wall time, model calls and latency |
| Failures · 失败 | Target unseen, detection missed, wrong instance, blocked path, late STOP |
