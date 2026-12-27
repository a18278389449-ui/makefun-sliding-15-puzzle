# Sliding 15-Puzzle Blitz — Fastest Solver

[![make.fun bounty](https://make.fun/badge/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012.svg)](https://make.fun/bounty/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012)
[![rank](https://make.fun/badge/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012/a18278389449-ui/makefun-sliding-15-puzzle/rank.svg)](https://make.fun/bounty/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012)
[![reward](https://make.fun/badge/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012/a18278389449-ui/makefun-sliding-15-puzzle/reward.svg)](https://make.fun/bounty/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012)

## 作品说明

15 拼图（4×4 滑块拼图）最少步数求解器。先用逆序数加空格行奇偶性快速判断棋盘是否可解，无解直接返回 -1；可解时用 A* 搜索求最优步数，启发函数为曼哈顿距离加线性冲突（linear conflict），在保持最优性的同时大幅剪枝。

## 运行方式

从标准输入喂入 16 个数（0 表示空格，目标为 1 到 15 依次排列、空格在右下角），空格或逗号分隔均可：

```bash
echo "1 2 3 4 5 6 7 8 9 10 11 12 13 14 0 15" | python3 main.py
# 输出: 1
```

输出为最少移动步数；棋盘无解或输入不合法（个数不对、重复、越界）时输出 -1。

## 实现说明

- 可解性预判：逆序数与空格自底行数之和为偶数则无解。
- A* 搜索：优先队列按 f = g + h 展开，`best_g` 记录每个棋盘的最优已知步数避免重复展开。
- 启发函数：预计算每块瓷砖在每个位置的曼哈顿距离，再叠加行、列线性冲突的额外代价。
