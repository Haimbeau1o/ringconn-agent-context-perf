# RingConn 指环项目：上下文适配与性能优化（中文）

## 1) 业务问题

RingConn 健康对话场景中，用户问题通常同时依赖三类信息：

- 最近对话记忆（短期上下文）
- 时序健康事件（行为随时间演变）
- 用户画像属性（稳定背景）

改造前的主要问题：

1. 三类上下文串行拉取，链路尾延迟偏高。
2. 健康行为语义会随时间反转，静态拼接易产生冲突。
3. Agent 协同路径在低置信场景缺少统一回退口径。

## 2) 技术原理

采用“并行 fan-out + reduce + 冲突消解 + 回退策略”的最小可解释链路：

```text
Query
  -> fetch recent memory (Redis-like)
  -> fetch temporal events (Zep-like)
  -> fetch profile (SQL-like)
  -> parallel map
  -> reduce merge by priority + recency
  -> conflict resolver
  -> response planner
  -> fallback when confidence is low
```

关键机制：

- 将上下文获取从串行改为并行，降低等待时间叠加。
- 在合并阶段引入“时间优先”冲突消解规则。
- 低置信或冲突无法解时转澄清，不强行硬答。

## 3) 复现条件

最小复现以合成数据完成，不依赖任何内部服务：

1. 数据：`data/synthetic_health_dialogs.jsonl`
2. 两种模式：`serial` vs `parallel`
3. 固定参数：并发、重复次数、同一数据集
4. 输出：`artifacts/*.json`，含 p50/p95/p99、内存、错误率

示例命令：

```bash
python -m src.benchmark.run --mode serial --dataset data/synthetic_health_dialogs.jsonl --concurrency 10 --repeat 3 --out artifacts/serial.json
python -m src.benchmark.run --mode parallel --dataset data/synthetic_health_dialogs.jsonl --concurrency 10 --repeat 3 --out artifacts/parallel.json
```

## 4) 结果证据

已确认可公开指标（见 `docs/project/evidence-ledger.csv`）：

- `core_p95_ms`: `6000 -> 4200`（`CONFIRMED`）
- `memory_usage_change`: `-45%`（`CONFIRMED`）

待补证据字段（`PLACEHOLDER`）：

- 压测窗口
- 样本规模
- 并发档位细分
- 内部统计脚本路径

## 5) 能力映射

本项目主要证明：

1. 系统设计：多源上下文链路重构与冲突治理。
2. 后端性能：串行到并行的尾延迟优化。
3. 稳定性工程：低置信回退与可解释降级。
4. Agent 编排：复杂路径下的协同与风险控制。

## 6) 边界与失败

边界：

- 本仓库不复刻生产系统，仅提供可解释最小复现。
- 仅使用公开事实和合成数据，不使用真实用户数据。

失败与修正案例（可口述）：

- 失败：并发合并早期未处理时间冲突，出现旧事实覆盖新状态。
- 修正：在 reduce 阶段加入 `temporal_override` 规则，优先最新有效事件。
- 剩余风险：当事件时间戳缺失时需回退到澄清策略。

## 证据追溯

- 指标台账：`docs/project/evidence-ledger.csv`
- 指标字典：`docs/project/metric-dictionary.md`
- 披露边界：`docs/compliance/public-disclosure-boundary.md`
