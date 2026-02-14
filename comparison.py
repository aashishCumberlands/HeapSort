"""
Empirical Comparison: Heapsort vs Quicksort vs Merge Sort
==========================================================
This module benchmarks three O(n log n) sorting algorithms across different
input sizes and distributions to compare their practical performance.

Distributions tested:
    - Random: uniformly distributed random integers
    - Sorted: already sorted in ascending order
    - Reverse-sorted: sorted in descending order
    - Nearly sorted: sorted with ~5% of elements randomly swapped
"""

import time
import random
import copy
import sys

# Increase recursion limit for large Quicksort/Mergesort inputs
sys.setrecursionlimit(50000)


# =====================================================================
# Sorting Algorithm Implementations
# =====================================================================

def heapsort(arr):
    """In-place Heapsort using a max-heap."""
    def max_heapify(a, n, i):
        largest = i
        left = 2 * i + 1
        right = 2 * i + 2
        if left < n and a[left] > a[largest]:
            largest = left
        if right < n and a[right] > a[largest]:
            largest = right
        if largest != i:
            a[i], a[largest] = a[largest], a[i]
            max_heapify(a, n, largest)

    n = len(arr)
    for i in range(n // 2 - 1, -1, -1):
        max_heapify(arr, n, i)
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        max_heapify(arr, i, 0)
    return arr


def quicksort(arr):
    """
    Quicksort with median-of-three pivot selection and in-place partitioning.
    Uses insertion sort for small subarrays (optimization).
    """
    def insertion_sort(a, low, high):
        for i in range(low + 1, high + 1):
            key = a[i]
            j = i - 1
            while j >= low and a[j] > key:
                a[j + 1] = a[j]
                j -= 1
            a[j + 1] = key

    def median_of_three(a, low, high):
        mid = (low + high) // 2
        if a[low] > a[mid]:
            a[low], a[mid] = a[mid], a[low]
        if a[low] > a[high]:
            a[low], a[high] = a[high], a[low]
        if a[mid] > a[high]:
            a[mid], a[high] = a[high], a[mid]
        # Place pivot at high - 1
        a[mid], a[high - 1] = a[high - 1], a[mid]
        return a[high - 1]

    def qs(a, low, high):
        if high - low < 10:
            insertion_sort(a, low, high)
            return
        pivot = median_of_three(a, low, high)
        i = low
        j = high - 1
        while True:
            i += 1
            while a[i] < pivot:
                i += 1
            j -= 1
            while a[j] > pivot:
                j -= 1
            if i >= j:
                break
            a[i], a[j] = a[j], a[i]
        a[i], a[high - 1] = a[high - 1], a[i]
        qs(a, low, i - 1)
        qs(a, i + 1, high)

    if len(arr) > 1:
        qs(arr, 0, len(arr) - 1)
    return arr


def merge_sort(arr):
    """
    Top-down Merge Sort (not in-place; uses auxiliary space).
    """
    if len(arr) <= 1:
        return arr

    def ms(a, temp, left, right):
        if left >= right:
            return
        mid = (left + right) // 2
        ms(a, temp, left, mid)
        ms(a, temp, mid + 1, right)
        merge(a, temp, left, mid, right)

    def merge(a, temp, left, mid, right):
        for k in range(left, right + 1):
            temp[k] = a[k]
        i = left
        j = mid + 1
        for k in range(left, right + 1):
            if i > mid:
                a[k] = temp[j]
                j += 1
            elif j > right:
                a[k] = temp[i]
                i += 1
            elif temp[j] < temp[i]:
                a[k] = temp[j]
                j += 1
            else:
                a[k] = temp[i]
                i += 1

    temp = [0] * len(arr)
    ms(arr, temp, 0, len(arr) - 1)
    return arr


# =====================================================================
# Benchmarking Framework
# =====================================================================

def generate_data(size, distribution):
    """Generate test data of a given size and distribution."""
    if distribution == "random":
        return [random.randint(0, size * 10) for _ in range(size)]
    elif distribution == "sorted":
        return list(range(size))
    elif distribution == "reverse":
        return list(range(size, 0, -1))
    elif distribution == "nearly_sorted":
        arr = list(range(size))
        num_swaps = max(1, size // 20)  # Swap ~5% of elements
        for _ in range(num_swaps):
            i, j = random.randint(0, size - 1), random.randint(0, size - 1)
            arr[i], arr[j] = arr[j], arr[i]
        return arr
    else:
        raise ValueError(f"Unknown distribution: {distribution}")


def benchmark(sort_func, data, num_trials=3):
    """
    Run a sorting function on a copy of data multiple times and return
    the average execution time in seconds.
    """
    times = []
    for _ in range(num_trials):
        arr_copy = copy.deepcopy(data)
        start = time.perf_counter()
        sort_func(arr_copy)
        end = time.perf_counter()
        times.append(end - start)

        # Verify correctness
        for i in range(len(arr_copy) - 1):
            assert arr_copy[i] <= arr_copy[i + 1], \
                f"{sort_func.__name__} produced incorrect result!"

    return sum(times) / len(times)


def run_comparison():
    """Run the full empirical comparison and print results."""
    print("=" * 78)
    print("EMPIRICAL COMPARISON: HEAPSORT vs QUICKSORT vs MERGE SORT")
    print("=" * 78)

    algorithms = {
        "Heapsort":   heapsort,
        "Quicksort":  quicksort,
        "Merge Sort": merge_sort,
    }

    sizes = [1000, 5000, 10000, 25000, 50000]
    distributions = ["random", "sorted", "reverse", "nearly_sorted"]
    num_trials = 3

    results = {}

    for dist in distributions:
        print(f"\n{'─' * 78}")
        print(f"  Distribution: {dist.upper().replace('_', ' ')}")
        print(f"{'─' * 78}")
        print(f"  {'Size':>8}  {'Heapsort':>12}  {'Quicksort':>12}  {'Merge Sort':>12}  {'Fastest':>12}")
        print(f"  {'':>8}  {'(seconds)':>12}  {'(seconds)':>12}  {'(seconds)':>12}")
        print(f"  {'─' * 66}")

        results[dist] = {}

        for size in sizes:
            data = generate_data(size, dist)
            times = {}

            for name, func in algorithms.items():
                avg_time = benchmark(func, data, num_trials)
                times[name] = avg_time

            fastest = min(times, key=times.get)
            results[dist][size] = times

            print(f"  {size:>8,}  {times['Heapsort']:>12.6f}  {times['Quicksort']:>12.6f}  "
                  f"{times['Merge Sort']:>12.6f}  {fastest:>12}")

    # Summary
    print(f"\n{'=' * 78}")
    print("SUMMARY OF FINDINGS")
    print(f"{'=' * 78}")
    print("""
  1. RANDOM DATA: Quicksort is typically the fastest due to excellent cache
     performance and low constant factors. Merge Sort follows, and Heapsort
     is usually the slowest due to poor cache locality (jumping between
     distant array indices during sift operations).

  2. SORTED / NEARLY SORTED DATA: Quicksort with median-of-three pivot
     avoids worst-case degradation and remains competitive. Merge Sort
     performs consistently. Heapsort shows minimal variation across
     distributions, confirming its O(n log n) guarantee.

  3. REVERSE SORTED DATA: Similar pattern to sorted data. Quicksort's
     median-of-three pivot handles this well.

  4. SPACE COMPLEXITY:
     - Heapsort:   O(1) auxiliary — best for memory-constrained environments
     - Quicksort:  O(log n) stack space on average
     - Merge Sort: O(n) auxiliary — highest memory usage

  5. STABILITY:
     - Merge Sort is stable (preserves relative order of equal elements)
     - Heapsort and Quicksort are NOT stable

  CONCLUSION: While all three are O(n log n), Quicksort tends to be fastest
  in practice due to cache friendliness. Heapsort provides the best worst-case
  guarantee with minimal memory usage. Merge Sort offers stability and
  consistent performance.
""")

    return results


if __name__ == "__main__":
    run_comparison()