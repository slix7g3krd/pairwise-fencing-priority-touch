# pairwise-fencing-priority-touch

## 领域

游戏、图形与多媒体

## 主题

击剑交锋优先权与剑尖判定

## 说明

剑尖扫掠采样、双机时钟对齐、剑条姿态提交门。

初始状态下 `game/fencing.py` 中所有函数抛出 `NotImplementedError`，测试全部失败。
修复实现后运行：

```bash
python -m pytest -q
```

期望全部通过。
