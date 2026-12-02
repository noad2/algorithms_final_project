from impls import *
from time import monotonic_ns
from random import random
from numpy import log
import matplotlib.pyplot as plt

L2 = 1000
L3 = 10000
L4 = 10000000

T_SORTED = 0
T_SORTED_REVERSE = 1
T_RANDOM = 2


def T_NAME(x: int):
    if x == 0:
        return "sorted"
    if x == 1:
        return "reverse sorted"
    return "random"


def generate(n: int, t: int):
    """
    Fill an array of size n with random integers.
    Either sorted, reverse sorted, or random
    """
    result = []
    for i in range(n):
        result.append(int(random() * 1000))

    if t == 0:
        result.sort()
    if t == 1:
        result.sort(reverse=True)
    return result


def benchmark(fn, n: int, impl: str):
    start = monotonic_ns()
    fn()
    t = (monotonic_ns() - start) / 1000000000
    print(f"{impl:<10} | {n:<10} | {t:<10}")

    return t


sizes = [L2, L3, L4]

# for t in [T_SORTED, T_SORTED_REVERSE, T_RANDOM]:
#     print(f"{T_NAME(t):^40}")
#     print(f"{'Impl':<10} | {'Size':<10} | {'Time Elapsed (s)':<10}  ")
#     print("-" * 42)
#     for n in sizes:
#         g = generate(n, t)
#         t1 = benchmark(lambda: heapify_bubdown(g), n, "BUBDOWN")
#         g = generate(n, t)
#         t2 = benchmark(lambda: heapify_bubdown_then_bubup(g), n, "UPTHENDOWN")
#         g = generate(n, t)
#         t3 = benchmark(lambda: heapify_bubup(g), n, "BUBUP")
#
#         print("-" * 42)


def plot(impl: str, t: str, times: list):
    plt.title(f"Benchmark {t} {impl} - sizes ~ times")
    plt.plot(sizes, times, marker="o")
    plt.xlabel("size")
    plt.ylabel("time")
    plt.savefig(f"./graphs/{impl}{t}.jpg")


for t in [T_SORTED, T_SORTED_REVERSE, T_RANDOM]:
    print(f"{T_NAME(t):^40}")
    print(f"{'Impl':<10} | {'Size':<10} | {'Time Elapsed (s)':<10}  ")
    print("-" * 42)
    for impl in ["Bubble Down", "Bubble Up Then Down", "Bubble Up"]:
        g = generate(sizes[0], t)
        t1 = benchmark(lambda: heapify_bubdown(g), sizes[0], impl)
        g = generate(sizes[1], t)
        t2 = benchmark(lambda: heapify_bubdown_then_bubup(g), sizes[1], impl)
        g = generate(sizes[2], t)
        t3 = benchmark(lambda: heapify_bubup(g), sizes[2], impl)

        plot(impl, T_NAME(t), [t1, t2, t3])
