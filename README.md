# Assignment 4: Heap Data Structures — Implementation, Analysis, and Applications

## Overview

This repository contains implementations and analysis of heap-based data structures, including Heapsort, a max-heap priority queue, and a task scheduler simulation.

## Repository Structure

```
├── heapsort.py          # Heapsort implementation with demo
├── priority_queue.py    # Priority Queue (max-heap) with Task class & scheduler
├── comparison.py        # Empirical benchmarking: Heapsort vs Quicksort vs Merge Sort
├── report.docx          # Detailed analysis report
└── README.md            # This file
```

## How to Run

**Requirements:** Python 3.8+ (no external dependencies)

### 1. Heapsort Demonstration

```bash
python heapsort.py
```

Runs heapsort on various input types (random, sorted, reverse-sorted, duplicates, edge cases) and verifies correctness.

### 2. Priority Queue & Task Scheduler

```bash
python priority_queue.py
```

Demonstrates all priority queue operations (insert, extract_max, increase_key, decrease_key) and runs a task scheduler simulation showing real-world usage.

### 3. Sorting Algorithm Comparison

```bash
python comparison.py
```

Benchmarks Heapsort, Quicksort (median-of-three), and Merge Sort across 5 input sizes (1K–50K) and 4 distributions (random, sorted, reverse, nearly sorted). Outputs a formatted table of results.

## Summary of Findings

### Heapsort Analysis

| Case    | Time Complexity | Explanation                                                                                  |
| ------- | --------------- | -------------------------------------------------------------------------------------------- |
| Best    | O(n log n)      | Even with identical elements, build-heap is O(n) and n extract operations each take O(log n) |
| Average | O(n log n)      | Each of the n extractions requires sifting down through O(log n) levels                      |
| Worst   | O(n log n)      | Guaranteed — no pathological inputs unlike Quicksort                                         |
| Space   | O(1)            | Sorts in-place using only constant extra memory                                              |

### Priority Queue Operations

| Operation      | Time Complexity | Notes                           |
| -------------- | --------------- | ------------------------------- |
| insert()       | O(log n)        | Append + sift up                |
| extract_max()  | O(log n)        | Swap root with last + sift down |
| increase_key() | O(log n)        | Update priority + sift up       |
| decrease_key() | O(log n)        | Update priority + sift down     |
| peek()         | O(1)            | Return root                     |
| is_empty()     | O(1)            | Check length                    |

### Empirical Comparison Results

- **Quicksort** is consistently fastest across all distributions due to cache-friendly sequential access patterns and low constant factors.
- **Merge Sort** is second, offering stable sorting and consistent O(n log n) performance.
- **Heapsort** is the slowest in practice due to poor cache locality (non-sequential memory access during sift operations), but offers the best worst-case guarantee with O(1) auxiliary space.

### Design Choices

- **Array-based heap:** Chosen for O(1) index-based parent/child access and cache-friendly contiguous memory layout.
- **Max-heap:** Higher priority values are served first, matching common scheduling conventions.
- **Index map:** A dictionary mapping task IDs to heap indices enables O(1) lookup for increase/decrease_key operations.

## Author

Assignment 4 — Heap Data Structures
