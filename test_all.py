"""
Test Suite for Heapsort and Priority Queue Implementations
===========================================================
Run with:  python test_all.py
"""

import sys
import random
import time

# Import our implementations
from heapsort import heapsort, max_heapify, build_max_heap, verify_sorted
from priority_queue import Task, MaxHeapPriorityQueue, TaskScheduler


class TestRunner:
    """Simple test runner with pass/fail tracking."""

    def __init__(self):
        self.passed = 0
        self.failed = 0
        self.errors = []

    def test(self, name, condition, detail=""):
        if condition:
            self.passed += 1
            print(f"  ✓ {name}")
        else:
            self.failed += 1
            self.errors.append(name)
            print(f"  ✗ {name} — {detail}")

    def section(self, title):
        print(f"\n{'=' * 60}")
        print(f"  {title}")
        print(f"{'=' * 60}")

    def summary(self):
        total = self.passed + self.failed
        print(f"\n{'=' * 60}")
        print(f"  RESULTS: {self.passed}/{total} passed, {self.failed} failed")
        print(f"{'=' * 60}")
        if self.errors:
            print("  Failed tests:")
            for e in self.errors:
                print(f"    - {e}")
        print()
        return self.failed == 0


runner = TestRunner()

# =====================================================================
# 1. HEAPSORT TESTS
# =====================================================================
runner.section("HEAPSORT — Correctness Tests")

# Basic cases
arr = [4, 10, 3, 5, 1]
heapsort(arr)
runner.test("Sort small array", arr == [1, 3, 4, 5, 10], f"Got {arr}")

arr = []
heapsort(arr)
runner.test("Empty array", arr == [], f"Got {arr}")

arr = [42]
heapsort(arr)
runner.test("Single element", arr == [42], f"Got {arr}")

arr = [2, 1]
heapsort(arr)
runner.test("Two elements", arr == [1, 2], f"Got {arr}")

arr = [1, 1, 1, 1, 1]
heapsort(arr)
runner.test("All duplicates", arr == [1, 1, 1, 1, 1], f"Got {arr}")

# Already sorted
arr = list(range(1, 21))
heapsort(arr)
runner.test("Already sorted (20 elements)", arr == list(range(1, 21)), f"Got {arr[:5]}...")

# Reverse sorted
arr = list(range(20, 0, -1))
heapsort(arr)
runner.test("Reverse sorted (20 elements)", arr == list(range(1, 21)), f"Got {arr[:5]}...")

# Negative numbers
arr = [-3, -1, -7, -4, -2]
heapsort(arr)
runner.test("Negative numbers", arr == [-7, -4, -3, -2, -1], f"Got {arr}")

# Mixed positive and negative
arr = [3, -1, 4, -1, 5, -9, 2, 6]
heapsort(arr)
runner.test("Mixed pos/neg", verify_sorted(arr), f"Got {arr}")

# Large random array
arr = [random.randint(-10000, 10000) for _ in range(10000)]
heapsort(arr)
runner.test("Large random array (10,000 elements)", verify_sorted(arr))

# Stress test — verify against Python's built-in sort
for i in range(10):
    arr = [random.randint(0, 1000) for _ in range(random.randint(0, 500))]
    expected = sorted(arr)
    heapsort(arr)
    if arr != expected:
        runner.test(f"Stress test round {i+1}", False, f"Mismatch on array of size {len(arr)}")
        break
else:
    runner.test("Stress test (10 random rounds)", True)


# =====================================================================
# 2. MAX-HEAPIFY / BUILD-MAX-HEAP TESTS
# =====================================================================
runner.section("HEAP OPERATIONS — Unit Tests")

def is_max_heap(arr, n=None):
    """Check if array satisfies the max-heap property."""
    if n is None:
        n = len(arr)
    for i in range(n):
        left = 2 * i + 1
        right = 2 * i + 2
        if left < n and arr[left] > arr[i]:
            return False
        if right < n and arr[right] > arr[i]:
            return False
    return True

arr = [1, 14, 10, 8, 7, 9, 3, 2, 4, 6]
# Subtrees rooted at children of 0 are valid heaps, but root violates
max_heapify(arr, len(arr), 0)
runner.test("max_heapify fixes root violation", is_max_heap(arr) or arr[0] == 14,
            f"Got {arr}")

arr = [random.randint(0, 100) for _ in range(50)]
build_max_heap(arr)
runner.test("build_max_heap produces valid max-heap", is_max_heap(arr))

arr = [1]
build_max_heap(arr)
runner.test("build_max_heap on single element", is_max_heap(arr))


# =====================================================================
# 3. PRIORITY QUEUE TESTS
# =====================================================================
runner.section("PRIORITY QUEUE — Core Operations")

# --- insert + extract_max ---
pq = MaxHeapPriorityQueue()
runner.test("New PQ is empty", pq.is_empty())
runner.test("Size of empty PQ is 0", pq.size() == 0)

pq.insert(Task("t1", 10, "Task 1"))
runner.test("After insert, not empty", not pq.is_empty())
runner.test("After insert, size is 1", pq.size() == 1)
runner.test("Peek returns inserted task", pq.peek().task_id == "t1")

pq.insert(Task("t2", 20, "Task 2"))
pq.insert(Task("t3", 5, "Task 3"))
runner.test("Peek returns highest priority", pq.peek().priority == 20)

# Extract all and verify order
extracted = []
while not pq.is_empty():
    extracted.append(pq.extract_max().priority)
runner.test("extract_max returns in priority order", extracted == [20, 10, 5],
            f"Got {extracted}")

runner.test("PQ empty after extracting all", pq.is_empty())

# --- Extract from empty ---
try:
    pq.extract_max()
    runner.test("extract_max on empty raises error", False)
except IndexError:
    runner.test("extract_max on empty raises IndexError", True)

# --- Duplicate task ID ---
pq2 = MaxHeapPriorityQueue()
pq2.insert(Task("dup", 5))
try:
    pq2.insert(Task("dup", 10))
    runner.test("Duplicate ID raises error", False)
except ValueError:
    runner.test("Duplicate ID raises ValueError", True)

# --- increase_key ---
runner.section("PRIORITY QUEUE — increase_key / decrease_key")

pq3 = MaxHeapPriorityQueue()
pq3.insert(Task("a", 1, "Low"))
pq3.insert(Task("b", 10, "High"))
pq3.insert(Task("c", 5, "Mid"))

pq3.increase_key("a", 20)
runner.test("increase_key moves task to top", pq3.peek().task_id == "a")
runner.test("increased priority is correct", pq3.peek().priority == 20)

# Invalid increase (lower value)
try:
    pq3.increase_key("b", 1)
    runner.test("increase_key with lower value raises error", False)
except ValueError:
    runner.test("increase_key with lower value raises ValueError", True)

# Non-existent task
try:
    pq3.increase_key("nonexistent", 50)
    runner.test("increase_key on missing task raises error", False)
except KeyError:
    runner.test("increase_key on missing task raises KeyError", True)

# --- decrease_key ---
pq4 = MaxHeapPriorityQueue()
pq4.insert(Task("x", 30, "Top"))
pq4.insert(Task("y", 20, "Mid"))
pq4.insert(Task("z", 10, "Low"))

pq4.decrease_key("x", 1)
runner.test("decrease_key demotes task", pq4.peek().task_id == "y")
runner.test("decreased priority is correct", pq4._heap[pq4._index_map["x"]].priority == 1)

# Extract all and verify new order
order = []
while not pq4.is_empty():
    order.append(pq4.extract_max().task_id)
runner.test("Correct order after decrease_key", order == ["y", "z", "x"],
            f"Got {order}")

# Invalid decrease (higher value)
pq5 = MaxHeapPriorityQueue()
pq5.insert(Task("m", 10))
try:
    pq5.decrease_key("m", 20)
    runner.test("decrease_key with higher value raises error", False)
except ValueError:
    runner.test("decrease_key with higher value raises ValueError", True)


# =====================================================================
# 4. PRIORITY QUEUE — Stress Tests
# =====================================================================
runner.section("PRIORITY QUEUE — Stress Tests")

pq_stress = MaxHeapPriorityQueue()
n = 1000
tasks = [(f"task_{i}", random.randint(1, 10000)) for i in range(n)]

for tid, pri in tasks:
    pq_stress.insert(Task(tid, pri))

runner.test(f"Inserted {n} tasks", pq_stress.size() == n)

# Extract all and verify descending order
prev_priority = float('inf')
all_descending = True
for _ in range(n):
    t = pq_stress.extract_max()
    if t.priority > prev_priority:
        all_descending = False
        break
    prev_priority = t.priority

runner.test(f"All {n} extracted in descending priority order", all_descending)
runner.test("PQ empty after full extraction", pq_stress.is_empty())

# Interleaved insert + extract
pq_mixed = MaxHeapPriorityQueue()
for i in range(100):
    pq_mixed.insert(Task(f"mix_{i}", random.randint(1, 500)))
    if i % 3 == 0 and not pq_mixed.is_empty():
        pq_mixed.extract_max()

remaining = []
while not pq_mixed.is_empty():
    remaining.append(pq_mixed.extract_max().priority)

is_desc = all(remaining[i] >= remaining[i+1] for i in range(len(remaining)-1))
runner.test("Interleaved insert/extract maintains heap order", is_desc)


# =====================================================================
# 5. TASK SCHEDULER TESTS
# =====================================================================
runner.section("TASK SCHEDULER — Integration Tests")

sched = TaskScheduler()
id1 = sched.add_task("Low task", 1)
id2 = sched.add_task("High task", 100)
id3 = sched.add_task("Mid task", 50)

task = sched.execute_next()
runner.test("Scheduler executes highest priority first", task.priority == 100)

sched.escalate_task(id1, 200)
task = sched.execute_next()
runner.test("Escalated task executes next", task.task_id == id1)

task = sched.execute_next()
runner.test("Remaining task executes last", task.task_id == id3)

result = sched.execute_next()
runner.test("Execute on empty scheduler returns None", result is None)

runner.test("Completed list has 3 tasks", len(sched.completed) == 3)


# =====================================================================
# 6. PERFORMANCE TESTS
# =====================================================================
runner.section("PERFORMANCE — Timing Checks")

# Heapsort should handle 100K elements in reasonable time
arr = [random.randint(0, 1000000) for _ in range(100000)]
start = time.perf_counter()
heapsort(arr)
elapsed = time.perf_counter() - start
runner.test(f"Heapsort 100K elements in < 5s (took {elapsed:.3f}s)", elapsed < 5)
runner.test("Heapsort 100K result is sorted", verify_sorted(arr))

# PQ insert + extract 50K elements
pq_perf = MaxHeapPriorityQueue()
start = time.perf_counter()
for i in range(50000):
    pq_perf.insert(Task(f"p{i}", random.randint(1, 100000)))
insert_time = time.perf_counter() - start

start = time.perf_counter()
for _ in range(50000):
    pq_perf.extract_max()
extract_time = time.perf_counter() - start

runner.test(f"PQ insert 50K in < 5s (took {insert_time:.3f}s)", insert_time < 5)
runner.test(f"PQ extract 50K in < 5s (took {extract_time:.3f}s)", extract_time < 5)


# =====================================================================
# SUMMARY
# =====================================================================
success = runner.summary()
sys.exit(0 if success else 1)