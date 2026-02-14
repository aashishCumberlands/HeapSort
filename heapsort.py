"""
Heapsort Implementation and Analysis
=====================================
This module implements the Heapsort algorithm using a max-heap built in-place
on an array. It includes helper functions for heap operations and a demonstration
with various input distributions.

Time Complexity:
    - Best Case:  O(n log n)
    - Average Case: O(n log n)
    - Worst Case:  O(n log n)

Space Complexity: O(1) auxiliary (in-place sorting)
"""

import time
import random
import copy


def max_heapify(arr, n, i):
    """
    Maintain the max-heap property for a subtree rooted at index i.

    Given that the binary trees rooted at left(i) and right(i) are max-heaps,
    but arr[i] might be smaller than its children, this function "sinks" arr[i]
    down the heap until the max-heap property is restored.

    Parameters:
        arr (list): The array representing the heap.
        n (int): The size of the heap (number of elements to consider).
        i (int): The index of the root of the subtree to heapify.

    Time Complexity: O(log n) - proportional to the height of the subtree.
    """
    largest = i         # Initialize largest as root
    left = 2 * i + 1    # Left child index
    right = 2 * i + 2   # Right child index

    # Check if left child exists and is greater than root
    if left < n and arr[left] > arr[largest]:
        largest = left

    # Check if right child exists and is greater than current largest
    if right < n and arr[right] > arr[largest]:
        largest = right

    # If largest is not root, swap and continue heapifying
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        max_heapify(arr, n, largest)


def build_max_heap(arr):
    """
    Build a max-heap from an unordered array.

    Starts from the last non-leaf node and calls max_heapify on each node
    moving upward to the root. This is the bottom-up heap construction.

    Parameters:
        arr (list): The array to be transformed into a max-heap.

    Time Complexity: O(n) - although each call to max_heapify is O(log n),
    the total work across all calls is bounded by O(n) due to the varying
    heights of the subtrees.
    """
    n = len(arr)
    # Start from the last non-leaf node and heapify each node
    # The last non-leaf node is at index (n // 2 - 1)
    for i in range(n // 2 - 1, -1, -1):
        max_heapify(arr, n, i)


def heapsort(arr):
    """
    Sort an array in ascending order using the Heapsort algorithm.

    Algorithm Steps:
        1. Build a max-heap from the input array.
        2. Repeatedly extract the maximum element (root) by swapping it
           with the last element of the heap, reducing the heap size by one,
           and restoring the heap property.

    Parameters:
        arr (list): The array to be sorted (modified in-place).

    Returns:
        list: The sorted array (same reference as input).

    Time Complexity: O(n log n) in all cases.
    Space Complexity: O(1) auxiliary space (in-place).
    """
    n = len(arr)

    # Step 1: Build a max-heap — O(n)
    build_max_heap(arr)

    # Step 2: Extract elements one by one — O(n log n)
    for i in range(n - 1, 0, -1):
        # Move current root (maximum) to end
        arr[0], arr[i] = arr[i], arr[0]
        # Restore max-heap property on reduced heap
        max_heapify(arr, i, 0)

    return arr


# =====================================================================
# Demonstration and Verification
# =====================================================================

def verify_sorted(arr):
    """Verify that an array is sorted in ascending order."""
    for i in range(len(arr) - 1):
        if arr[i] > arr[i + 1]:
            return False
    return True


def demo():
    """Demonstrate heapsort on various inputs."""
    print("=" * 60)
    print("HEAPSORT DEMONSTRATION")
    print("=" * 60)

    test_cases = {
        "Random array": [random.randint(1, 100) for _ in range(15)],
        "Already sorted": list(range(1, 16)),
        "Reverse sorted": list(range(15, 0, -1)),
        "All duplicates": [7] * 10,
        "Single element": [42],
        "Empty array": [],
        "Two elements (unsorted)": [5, 3],
    }

    for name, arr in test_cases.items():
        original = arr.copy()
        heapsort(arr)
        status = "PASS" if verify_sorted(arr) else "FAIL"
        print(f"\n{name}:")
        print(f"  Input:  {original}")
        print(f"  Output: {arr}")
        print(f"  Status: [{status}]")


if __name__ == "__main__":
    demo()