#!/usr/bin/env python3
"""CHSH game demo: why a normal computer cannot beat 75% without "cheating".

1. Enumerate every pre-written answer table for Alice and Bob (16 combinations)
   and show the best possible win rate is 75%.
2. Simulate the quantum prediction (about 85.4%). This only works because the
   program sees BOTH questions at once, i.e. Alice and Bob are "communicating".

Usage: python3 scripts/chsh_demo.py
"""
import itertools
import math
import random


def wins(a, b, x, y):
    # win if answers differ when x = y = 1, otherwise answers equal
    return (a ^ b) == (x & y)


# 1. Classical: Alice's table (a0, a1), Bob's table (b0, b1)
best = 0
for a0, a1, b0, b1 in itertools.product([0, 1], repeat=4):
    rate = sum(wins((a0, a1)[x], (b0, b1)[y], x, y) for x in (0, 1) for y in (0, 1)) / 4
    best = max(best, rate)
    print(f"Alice 表 ({a0},{a1})  Bob 表 ({b0},{b1})  勝率 {rate:.0%}")
print(f"\n所有事先寫好的策略中，最高勝率 = {best:.0%}\n")

# 2. Quantum prediction, simulated by one program that knows both angles
ALICE = {0: 0.0, 1: 45.0}
BOB = {0: 22.5, 1: -22.5}
N = 100_000
won = 0
for _ in range(N):
    x, y = random.randint(0, 1), random.randint(0, 1)
    p_same = math.cos(math.radians(ALICE[x] - BOB[y])) ** 2  # needs BOTH angles!
    a = random.randint(0, 1)
    b = a if random.random() < p_same else 1 - a
    won += wins(a, b, x, y)
print(f"模擬量子預測（程式同時知道兩邊的題目）：勝率 {won / N:.1%}")
print("這不是違反貝爾不等式：程式在算 b 時用到了 Alice 的角度，等於兩人在作弊溝通。")
