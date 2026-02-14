"""
Priority Queue Implementation Using a Binary Max-Heap
======================================================
This module implements a priority queue using an array-based binary max-heap.
It includes a Task class for representing scheduled tasks and a full-featured
scheduler simulation.

Data Structure Choice:
    We use a Python list (dynamic array) to represent the binary heap.
    Justification:
    - O(1) access to any element by index, which is essential for parent/child
      navigation: parent(i) = (i-1)//2, left(i) = 2i+1, right(i) = 2i+2.
    - Cache-friendly memory layout due to contiguous storage.
    - No pointer overhead compared to a linked tree representation.
    - Python lists handle dynamic resizing automatically.

Heap Type:
    Max-heap — the task with the highest priority value is served first.
    This aligns with common scheduling where higher priority numbers mean
    more urgent tasks (e.g., priority 10 > priority 1).
"""

import time as time_module


class Task:
    """
    Represents an individual task in the priority queue.

    Attributes:
        task_id (str): Unique identifier for the task.
        priority (int): Priority level (higher = more urgent in max-heap).
        arrival_time (float): Timestamp when the task was added.
        deadline (float): Optional deadline for the task.
        description (str): Human-readable description of the task.
    """

    def __init__(self, task_id, priority, description="", deadline=None):
        """
        Initialize a new Task.

        Parameters:
            task_id (str): Unique identifier.
            priority (int): Priority level.
            description (str): Task description.
            deadline (float): Optional deadline timestamp.
        """
        self.task_id = task_id
        self.priority = priority
        self.arrival_time = time_module.time()
        self.deadline = deadline
        self.description = description

    def __repr__(self):
        return (f"Task(id={self.task_id}, priority={self.priority}, "
                f"desc='{self.description}')")

    def __lt__(self, other):
        return self.priority < other.priority

    def __gt__(self, other):
        return self.priority > other.priority

    def __eq__(self, other):
        if not isinstance(other, Task):
            return False
        return self.task_id == other.task_id


class MaxHeapPriorityQueue:
    """
    A max-heap-based priority queue for Task objects.

    The heap is stored in a flat Python list where for an element at index i:
        - Parent index:      (i - 1) // 2
        - Left child index:  2 * i + 1
        - Right child index: 2 * i + 2

    This provides O(log n) insert, extract_max, and increase_key operations.

    Attributes:
        _heap (list[Task]): The underlying array storing heap elements.
        _index_map (dict[str, int]): Maps task_id -> index in the heap for
            O(1) lookup when modifying priorities.
    """

    def __init__(self):
        """Initialize an empty priority queue."""
        self._heap = []
        self._index_map = {}  # task_id -> heap index (for O(1) lookup)

    def _parent(self, i):
        """Return the parent index of index i."""
        return (i - 1) // 2

    def _left(self, i):
        """Return the left child index of index i."""
        return 2 * i + 1

    def _right(self, i):
        """Return the right child index of index i."""
        return 2 * i + 2

    def _swap(self, i, j):
        """Swap two elements and update the index map."""
        self._index_map[self._heap[i].task_id] = j
        self._index_map[self._heap[j].task_id] = i
        self._heap[i], self._heap[j] = self._heap[j], self._heap[i]

    def _sift_up(self, i):
        """
        Move element at index i upward to restore the max-heap property.

        Compares the element with its parent and swaps if the element has
        a higher priority, continuing until the heap property is satisfied
        or the root is reached.

        Time Complexity: O(log n) — at most the height of the tree.
        """
        while i > 0 and self._heap[i].priority > self._heap[self._parent(i)].priority:
            parent = self._parent(i)
            self._swap(i, parent)
            i = parent

    def _sift_down(self, i):
        """
        Move element at index i downward to restore the max-heap property.

        Compares the element with its children and swaps with the larger child
        if necessary, continuing down the tree.

        Time Complexity: O(log n) — at most the height of the tree.
        """
        n = len(self._heap)
        while True:
            largest = i
            left = self._left(i)
            right = self._right(i)

            if left < n and self._heap[left].priority > self._heap[largest].priority:
                largest = left
            if right < n and self._heap[right].priority > self._heap[largest].priority:
                largest = right

            if largest == i:
                break

            self._swap(i, largest)
            i = largest

    # ========================
    # Core Operations
    # ========================

    def insert(self, task):
        """
        Insert a new task into the priority queue.

        The task is appended to the end of the array (next available leaf
        position) and then "sifted up" to its correct position.

        Parameters:
            task (Task): The task to insert.

        Time Complexity: O(log n)
            - Appending to the array: O(1) amortized.
            - Sifting up: O(log n) in the worst case (element rises to root).

        Raises:
            ValueError: If a task with the same ID already exists.
        """
        if task.task_id in self._index_map:
            raise ValueError(f"Task with id '{task.task_id}' already exists.")

        # Add to end of heap
        self._heap.append(task)
        index = len(self._heap) - 1
        self._index_map[task.task_id] = index

        # Restore heap property by sifting up
        self._sift_up(index)

    def extract_max(self):
        """
        Remove and return the task with the highest priority.

        The root (maximum) is swapped with the last element, the last element
        is removed, and then the new root is "sifted down" to restore the
        heap property.

        Returns:
            Task: The task with the highest priority.

        Time Complexity: O(log n)
            - Swap and remove: O(1).
            - Sifting down: O(log n) in the worst case (element sinks to leaf).

        Raises:
            IndexError: If the priority queue is empty.
        """
        if self.is_empty():
            raise IndexError("extract_max called on an empty priority queue.")

        n = len(self._heap)

        if n == 1:
            task = self._heap.pop()
            del self._index_map[task.task_id]
            return task

        # Swap root with last element
        self._swap(0, n - 1)

        # Remove the maximum (now at the end)
        max_task = self._heap.pop()
        del self._index_map[max_task.task_id]

        # Restore heap property
        if self._heap:
            self._sift_down(0)

        return max_task

    def increase_key(self, task_id, new_priority):
        """
        Increase the priority of an existing task and adjust its position.

        After increasing the priority, the task may need to move up in the
        heap, so we sift it up.

        Parameters:
            task_id (str): The ID of the task to modify.
            new_priority (int): The new (higher) priority value.

        Time Complexity: O(log n)
            - Looking up the index: O(1) via the index map.
            - Sifting up: O(log n) in the worst case.

        Raises:
            KeyError: If the task_id is not found.
            ValueError: If new_priority is not greater than current priority.
        """
        if task_id not in self._index_map:
            raise KeyError(f"Task '{task_id}' not found in the priority queue.")

        index = self._index_map[task_id]
        current_priority = self._heap[index].priority

        if new_priority < current_priority:
            raise ValueError(
                f"New priority ({new_priority}) must be >= current priority "
                f"({current_priority}). Use decrease_key() instead."
            )

        self._heap[index].priority = new_priority
        self._sift_up(index)

    def decrease_key(self, task_id, new_priority):
        """
        Decrease the priority of an existing task and adjust its position.

        After decreasing the priority, the task may need to move down in the
        heap, so we sift it down.

        Parameters:
            task_id (str): The ID of the task to modify.
            new_priority (int): The new (lower) priority value.

        Time Complexity: O(log n)
            - Looking up the index: O(1) via the index map.
            - Sifting down: O(log n) in the worst case.

        Raises:
            KeyError: If the task_id is not found.
            ValueError: If new_priority is not less than current priority.
        """
        if task_id not in self._index_map:
            raise KeyError(f"Task '{task_id}' not found in the priority queue.")

        index = self._index_map[task_id]
        current_priority = self._heap[index].priority

        if new_priority > current_priority:
            raise ValueError(
                f"New priority ({new_priority}) must be <= current priority "
                f"({current_priority}). Use increase_key() instead."
            )

        self._heap[index].priority = new_priority
        self._sift_down(index)

    def peek(self):
        """
        Return the highest-priority task without removing it.

        Time Complexity: O(1)
        """
        if self.is_empty():
            raise IndexError("peek called on an empty priority queue.")
        return self._heap[0]

    def is_empty(self):
        """
        Check whether the priority queue is empty.

        Returns:
            bool: True if the queue contains no elements, False otherwise.

        Time Complexity: O(1)
        """
        return len(self._heap) == 0

    def size(self):
        """Return the number of elements in the priority queue."""
        return len(self._heap)

    def __len__(self):
        return self.size()

    def __repr__(self):
        return f"MaxHeapPriorityQueue(size={self.size()}, heap={self._heap})"


# =====================================================================
# Task Scheduler Simulation
# =====================================================================

class TaskScheduler:
    """
    A simple task scheduler that uses the MaxHeapPriorityQueue to manage
    and execute tasks in priority order.
    """

    def __init__(self):
        self.pq = MaxHeapPriorityQueue()
        self.completed = []
        self._next_id = 1

    def add_task(self, description, priority, deadline=None):
        """Add a new task to the scheduler."""
        task_id = f"T{self._next_id:03d}"
        self._next_id += 1
        task = Task(task_id, priority, description, deadline)
        self.pq.insert(task)
        print(f"  [ADDED]   {task}")
        return task_id

    def execute_next(self):
        """Execute the highest-priority task."""
        if self.pq.is_empty():
            print("  [INFO]    No tasks to execute.")
            return None
        task = self.pq.extract_max()
        self.completed.append(task)
        print(f"  [EXECUTE] {task}")
        return task

    def escalate_task(self, task_id, new_priority):
        """Increase the priority of a task (e.g., approaching deadline)."""
        self.pq.increase_key(task_id, new_priority)
        print(f"  [ESCALATE] Task {task_id} -> priority {new_priority}")

    def demote_task(self, task_id, new_priority):
        """Decrease the priority of a task."""
        self.pq.decrease_key(task_id, new_priority)
        print(f"  [DEMOTE]  Task {task_id} -> priority {new_priority}")

    def run_all(self):
        """Execute all remaining tasks in priority order."""
        print("\n  --- Executing all remaining tasks ---")
        while not self.pq.is_empty():
            self.execute_next()


def demo():
    """Demonstrate the priority queue and task scheduler."""
    print("=" * 60)
    print("PRIORITY QUEUE & TASK SCHEDULER DEMONSTRATION")
    print("=" * 60)

    # --- Part 1: Basic Priority Queue Operations ---
    print("\n--- Part 1: Basic Priority Queue Operations ---\n")
    pq = MaxHeapPriorityQueue()

    tasks = [
        Task("A", 5, "Low priority task"),
        Task("B", 15, "Medium priority task"),
        Task("C", 25, "High priority task"),
        Task("D", 10, "Another low task"),
        Task("E", 20, "Another medium task"),
    ]

    print("Inserting tasks:")
    for t in tasks:
        pq.insert(t)
        print(f"  Inserted: {t}")

    print(f"\nHeap size: {pq.size()}")
    print(f"Peek (max): {pq.peek()}")

    print("\nExtracting in priority order:")
    while not pq.is_empty():
        print(f"  Extracted: {pq.extract_max()}")

    # --- Part 2: increase_key / decrease_key ---
    print("\n--- Part 2: Modify Priority (increase/decrease key) ---\n")
    pq2 = MaxHeapPriorityQueue()
    pq2.insert(Task("X1", 10, "Task X1"))
    pq2.insert(Task("X2", 20, "Task X2"))
    pq2.insert(Task("X3", 5, "Task X3"))

    print(f"Before increase_key: max = {pq2.peek()}")
    pq2.increase_key("X3", 30)  # X3 goes from priority 5 to 30
    print(f"After increasing X3 to 30: max = {pq2.peek()}")

    pq2.decrease_key("X3", 1)  # X3 goes from priority 30 to 1
    print(f"After decreasing X3 to 1: max = {pq2.peek()}")

    # --- Part 3: Scheduler Simulation ---
    print("\n--- Part 3: Task Scheduler Simulation ---\n")
    scheduler = TaskScheduler()

    print("Phase 1: Adding initial tasks")
    id1 = scheduler.add_task("Write unit tests", priority=5)
    id2 = scheduler.add_task("Fix critical bug", priority=20)
    id3 = scheduler.add_task("Update documentation", priority=3)
    id4 = scheduler.add_task("Code review", priority=10)
    id5 = scheduler.add_task("Deploy to staging", priority=15)

    print("\nPhase 2: Execute highest priority task")
    scheduler.execute_next()  # Should execute "Fix critical bug"

    print("\nPhase 3: Escalate 'Write unit tests' (approaching deadline)")
    scheduler.escalate_task(id1, 25)

    print("\nPhase 4: Add an urgent hotfix")
    scheduler.add_task("Emergency hotfix", priority=30)

    print("\nPhase 5: Execute all remaining tasks in priority order")
    scheduler.run_all()

    print("\n--- Completed Tasks (in execution order) ---")
    for i, task in enumerate(scheduler.completed, 1):
        print(f"  {i}. {task}")


if __name__ == "__main__":
    demo()