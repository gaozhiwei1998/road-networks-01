# road-networks-01

[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/gaozhiwei1998/road-networks-01/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/gaozhiwei1998/road-networks-01/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

## 做法

`main.py`（Python 3.13，纯标准库）读 `/input` 中唯一文件，写 `/output/<id>.out`，每图一行「可达节点数 距离和」。

每图一次多源 Dijkstra（所有枢纽同时出发，不逐枢纽重跑）；输入整读一次 `map(int, data.split())` 在 C 里解析；邻接是每节点 (目标, 长度) 元组列表——本地实测比 counting-sort 平坦数组、平行数组、单 int 打包边都快；堆条目打包成单个 int（距离×8192+节点，N≤5000），本地实测在稠密/链式/零权图上胜过元组堆条目；`_heapq` 直引 C 加速器，避开只读沙箱里 heapq Python 层每次重编译。距离可超 2^32、和可超 10^13，全程 Python 整数。零长路、平行路、自环都不需特判：只在严格变短时松弛，过期堆条目按 dist[] 跳过。

## 本地验证

- 3 个公开样例（ex1/ex2/p1）逐行与 reference 一致。
- 自造压力集本地计时（解析后求解）：最大图 5000 节点/25000 路/10 枢纽×2 约 31 ms；稠密 300 节点/25000 路×3 约 27 ms；32 图混合约 36 ms。均远低于 0.75 s 单测上限。
