# Assignment 4: Heap Data Structures — Implementation, Analysis, and Applications

**Date:** February 2026

---

## Table of Contents

1. [Heapsort Implementation and Analysis](#1-heapsort-implementation-and-analysis)
2. [Empirical Comparison with Other Sorting Algorithms](#2-empirical-comparison-with-other-sorting-algorithms)
3. [Priority Queue Implementation](#3-priority-queue-implementation)
4. [Task Scheduler Simulation](#4-task-scheduler-simulation)
5. [Testing](#5-testing)
6. [Conclusion](#6-conclusion)

---

## 1. Heapsort Implementation and Analysis

### 1.1 Algorithm Overview

Heapsort is a comparison-based sorting algorithm that leverages the binary max-heap data structure. The algorithm operates in two main phases: (1) building a max-heap from the unsorted array, and (2) repeatedly extracting the maximum element and placing it at the end of the array.

The implementation uses an array-based representation of the binary heap, where for an element at index `i`, the parent is at index `(i-1)//2`, the left child is at `2i+1`, and the right child is at `2i+2`. This eliminates the need for explicit pointers and provides O(1) navigation between parent and child nodes.

### 1.2 Key Operations

**MAX-HEAPIFY(arr, n, i):** The core heap maintenance operation. Given that the subtrees rooted at the left and right children of node `i` are valid max-heaps, it ensures that the subtree rooted at `i` also satisfies the max-heap property by repeatedly swapping the node with its largest child until the correct position is found. Runs in **O(log n)** time.

**BUILD-MAX-HEAP(arr):** Converts an arbitrary array into a max-heap by calling MAX-HEAPIFY on every non-leaf node, starting from the last non-leaf and moving upward to the root. Although each individual call is O(log n), the aggregate cost is only **O(n)** because most nodes are near the bottom of the tree and require very little work.

**HEAPSORT(arr):** First calls BUILD-MAX-HEAP, then repeatedly swaps the root (maximum element) with the last unsorted element, reduces the heap size by one, and calls MAX-HEAPIFY on the new root. The extraction phase performs n−1 iterations, each costing O(log n), for a total of **O(n log n)**.

### 1.3 Time Complexity Analysis

| Case        | Complexity | Explanation                                                                                                                                                            |
| ----------- | ---------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Best**    | O(n log n) | Even when all elements are identical, the heap construction takes O(n) and n extraction operations each perform O(log n) comparisons during the sift-down phase.       |
| **Average** | O(n log n) | On random input, each extraction requires sifting down through approximately log n levels. The build-heap phase is O(n), dominated by the O(n log n) extraction phase. |
| **Worst**   | O(n log n) | Unlike Quicksort, Heapsort has no pathological inputs. Every extraction always requires at most O(log n) work regardless of input distribution.                        |

**Why O(n log n) in all cases:** The build-heap phase is O(n). The extraction phase performs exactly n−1 iterations, and each iteration involves one swap (O(1)) and one MAX-HEAPIFY call (O(log n)). Since MAX-HEAPIFY always traverses from the root toward a leaf, and the heap height is always ⌊log n⌋, each call is bounded by O(log n) regardless of the input. Therefore, the total time is O(n) + O(n log n) = **O(n log n)** in every case.

### 1.4 Space Complexity

Heapsort operates **in-place**, requiring only **O(1) auxiliary space** for temporary variables used during swaps. This is a significant advantage over Merge Sort, which requires O(n) auxiliary space. The only additional overhead is the O(log n) stack space used by the recursive MAX-HEAPIFY function, though this can be eliminated by using an iterative version.

### 1.5 Heapsort Demo Output

![Heapsort demo output](screenshots/heapsort_demo.png)

---

## 2. Empirical Comparison with Other Sorting Algorithms

### 2.1 Methodology

We benchmarked three O(n log n) sorting algorithms — Heapsort, Quicksort (with median-of-three pivot selection), and Merge Sort — on five input sizes (1,000 to 50,000 elements) across four distributions: random, sorted, reverse-sorted, and nearly sorted. Each measurement is the average of 3 trials.

### 2.2 Results

#### Random Distribution

![Comparison results — random distribution](screenshots/comparison_random.png)

#### Sorted Distribution

![Comparison results — sorted distribution](screenshots/comparison_sorted.png)

#### Reverse-Sorted Distribution

![Comparison results — reverse distribution](screenshots/comparison_reverse.png)

#### Nearly Sorted Distribution

![Comparison results — nearly sorted distribution](screenshots/comparison_nearly_sorted.png)

### 2.3 Analysis of Results

**Cache Performance:** Quicksort's partitioning accesses elements sequentially, which is highly cache-friendly. Heapsort's sift operations jump between distant array positions (parent-child relationships), leading to frequent cache misses that significantly impact real-world performance despite identical asymptotic complexity.

**Sorted/Nearly-Sorted Input:** Quicksort with median-of-three pivot selection avoids its O(n²) worst case on sorted inputs and actually performs best in this scenario due to optimal pivot selection. Heapsort shows almost no variation across distributions, confirming its robust O(n log n) guarantee.

**Space Trade-offs:** Heapsort's O(1) auxiliary space is its key advantage. Merge Sort requires O(n) extra space, and Quicksort uses O(log n) stack space on average. In memory-constrained environments, Heapsort is the preferred choice despite its slower wall-clock time.

**Stability:** Only Merge Sort is stable (preserves relative order of equal elements). Both Heapsort and Quicksort are unstable, which matters when sorting records by multiple keys.

| Algorithm  | Time (Worst) | Space    | Stable | Cache-Friendly |
| ---------- | ------------ | -------- | ------ | -------------- |
| Heapsort   | O(n log n)   | O(1)     | No     | Poor           |
| Quicksort  | O(n²)        | O(log n) | No     | Excellent      |
| Merge Sort | O(n log n)   | O(n)     | Yes    | Good           |

---

## 3. Priority Queue Implementation

### 3.1 Data Structure Design

The priority queue is implemented using a **Python list (dynamic array)** to represent a binary max-heap. This choice is justified by:

- **O(1) random access** enables efficient parent/child index calculations
- **Contiguous memory layout** provides good cache performance
- **Automatic resizing** with amortized O(1) append operations
- **No pointer overhead** compared to a linked tree representation

An auxiliary **dictionary (index_map)** maps task IDs to their current heap indices, enabling O(1) lookup when performing `increase_key` or `decrease_key` operations. Without this map, finding a task by ID would require an O(n) linear scan.

### 3.2 Task Class Design

The `Task` class encapsulates:

- `task_id` (str): unique identifier
- `priority` (int): higher values = more urgent
- `arrival_time` (float): timestamp recorded at creation
- `deadline` (float): optional deadline
- `description` (str): human-readable description

### 3.3 Heap Type Justification

A **max-heap** is used so that the highest-priority task is always at the root. This matches the common convention where higher priority numbers indicate more urgent tasks, and allows O(1) peek and O(log n) extraction of the most urgent task.

### 3.4 Core Operations and Complexity

| Operation                          | Time Complexity | Description                                                                                                                                                  |
| ---------------------------------- | --------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `insert(task)`                     | **O(log n)**    | Appends task to end of array (O(1) amortized), then sifts up to correct position. Worst case: element rises from leaf to root, traversing O(log n) levels.   |
| `extract_max()`                    | **O(log n)**    | Swaps root with last element (O(1)), removes last (O(1)), then sifts new root down. Worst case: element sinks from root to leaf, traversing O(log n) levels. |
| `increase_key(task, new_priority)` | **O(log n)**    | Locates task via index map (O(1)), updates priority, sifts up. Worst case: O(log n) levels to root.                                                          |
| `decrease_key(task, new_priority)` | **O(log n)**    | Locates task via index map (O(1)), updates priority, sifts down. Worst case: O(log n) levels to leaf.                                                        |
| `peek()`                           | **O(1)**        | Returns element at index 0 (root of max-heap).                                                                                                               |
| `is_empty()`                       | **O(1)**        | Checks whether array length is zero.                                                                                                                         |

### 3.5 Priority Queue Demo Output

![Priority queue demo output](screenshots/priority_queue_demo.png)

---

## 4. Task Scheduler Simulation

### 4.1 Design

The `TaskScheduler` class wraps the `MaxHeapPriorityQueue` to provide a higher-level interface for task management. It supports:

- Adding tasks with automatic ID assignment
- Executing the next highest-priority task
- Escalating tasks whose deadlines approach (`increase_key`)
- Demoting lower-priority tasks (`decrease_key`)
- Maintaining a completed tasks execution history

### 4.2 Simulation Walkthrough

The demonstration simulates a realistic development workflow:

1. Five tasks are added with varying priorities (3–20)
2. The highest-priority task ("Fix critical bug", priority 20) is executed first
3. "Write unit tests" is escalated from priority 5 → 25 (approaching deadline)
4. An emergency hotfix arrives at priority 30 and immediately becomes the top task
5. All remaining tasks execute in strict priority order

This demonstrates correct behavior through dynamic insertions, extractions, and priority modifications.

### 4.3 Scheduler Output

![Scheduler simulation output](screenshots/scheduler_output.png)

### 4.4 Real-World Applications

Heap-based priority queues are foundational in many real-world systems: operating system process schedulers, Dijkstra's shortest path algorithm, event-driven simulations, network QoS packet scheduling, and hospital emergency department triage systems.

---

## 5. Testing

### 5.1 Test Suite Overview

The test suite (`test_all.py`) contains **45 tests** organized into 6 categories:

| Category              | Tests | What's Covered                                          |
| --------------------- | ----- | ------------------------------------------------------- |
| Heapsort Correctness  | 11    | Edge cases, random arrays, negatives, stress tests      |
| Heap Operations       | 3     | max_heapify, build_max_heap validation                  |
| PQ Core Operations    | 10    | insert, extract_max, peek, empty checks, error handling |
| PQ Key Modification   | 8     | increase_key, decrease_key, error cases                 |
| PQ Stress Tests       | 4     | 1000-element extraction order, interleaved ops          |
| Scheduler Integration | 5     | Full workflow with escalation                           |
| Performance           | 4     | 100K heapsort, 50K PQ insert/extract timing             |

### 5.2 Running the Tests

```bash
python test_all.py
```

### 5.3 Test Results

![Test results — all 45 passing](screenshots/test_results.png)

---

## 6. Conclusion

This assignment demonstrates that heap data structures provide efficient, guaranteed O(n log n) sorting via Heapsort and O(log n) priority queue operations via binary heaps. While Heapsort is outperformed by Quicksort in practice due to cache locality differences, its O(1) space complexity and guaranteed worst-case performance make it valuable in memory-constrained and real-time contexts. The priority queue implementation, enhanced with an index map for O(1) task lookup, provides a robust foundation for task scheduling applications where dynamic priority modification is required.
