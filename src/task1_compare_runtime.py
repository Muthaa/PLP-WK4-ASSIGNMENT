"""Task 1 — small runtime comparison between manual vs itemgetter versions."""
import random
import timeit
from src.task1_sort_manual import sort_dicts as sort_manual
from src.task1_sort_ai import sort_dicts as sort_ai

def make_data(n=5000):
    return [{"name": f"id_{i}", "score": random.randint(0, 1000)} for i in range(n)]

def bench(func, data, key="score", repeat=5):
    t = timeit.timeit(lambda: func(data, key), number=repeat)
    return t / repeat

if __name__ == "__main__":
    data = make_data(20000)
    t_manual = bench(sort_manual, data)
    t_ai = bench(sort_ai, data)
    print(f"Manual (lambda) avg time: {t_manual:.6f}s")
    print(f"AI (itemgetter) avg time: {t_ai:.6f}s")
    print("Faster:", "AI (itemgetter)" if t_ai < t_manual else "Manual (lambda)")
