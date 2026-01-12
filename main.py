import math
from heapq import heappush, heappop
from time import sleep
from turtledemo.sorting_animate import partition
from typing import Callable
import time
import random


def get_data(size) -> list[int]:
    data = []
    for i in range(size):
        data.append(random.randint(1, 100))
    return data

def bubble_sort(data: list[int]) -> list[int]:
    for i in range(len(data) - 1):
        for j in range(len(data) - 1 - i):
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
    return data

def python_sort(data: list[int]) -> list[int]:
    return sorted(data)

def insertion_sort(data: list[int],left = 0,right = None) -> list[int]:
    if right is None:
        right = len(data) - 1
    for i in range(left + 1, right + 1):
        tmp = data[i]
        j = i - 1
        while j >= left and data[j] >= tmp:
            data[j+ 1] = data[j]
            j -= 1
        data[j+ 1] = tmp
    return data

def merge_sort(data: list[int]) -> list[int]:
    if len(data) <= 1:
        return data
    mid = len(data) // 2
    left_half = data[:mid]
    right_half = data[mid:]
    sorted_left = merge_sort(left_half)
    sorted_right = merge_sort(right_half)
    return merge(sorted_left, sorted_right)

def merge(left: list[int], right: list[int]) -> list[int]:
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

def quick_sort(data: list[int]) -> list[int]:
    def partition(low: int, high: int) -> int:
        pivot = data[high]
        i = low - 1
        for j in range(low, high):
            if data[j] <= pivot:
                i += 1
                data[i], data[j] = data[j], data[i]
        data[i+1], data[high] = data[high], data[i+1]
        return i + 1
    def quick_sort_internal(low,high) -> None:
        if low < high:
            pivot_index = partition(low, high)
            quick_sort_internal(low, pivot_index - 1)
            quick_sort_internal(pivot_index + 1, high)
    quick_sort_internal(0,len(data)-1)
    return data

def tim_sort(arr):
    # Initialize the minimum run size
    min_run = 32

    # Find the length of the array
    n = len(arr)

    # Traverse the array and do insertion sort on each segment of size min_run
    for i in range(0, n, min_run):
        insertion_sort(arr, i, min(i + min_run - 1, (n - 1)))

    # Start merging from size 32 (or min_run)
    size = min_run
    while size < n:
        # Divide the array into merge_size
        for start in range(0, n, size * 2):
            # Find the midpoint and endpoint of the left and right subarrays
            midpoint = start + size
            end = min((start + size * 2 - 1), (n - 1))

            # Merge the two subarrays
            merged_array = merge(arr[start:midpoint], arr[midpoint:end + 1])

            # Assign the merged array to the original array
            arr[start:start + len(merged_array)] = merged_array

        # Increase the merge size for the next iteration
        size *= 2

    return arr

import math

def intro_sort(arr):
    a = arr
    n = len(a)

    def swap(i, j):
        a[i], a[j] = a[j], a[i]

    def max_heap(i, heapN, begin):
        temp = a[begin + i - 1]

        while i <= heapN // 2:
            child = 2 * i

            if child < heapN and a[begin + child - 1] < a[begin + child]:
                child += 1

            if temp >= a[begin + child - 1]:
                break

            a[begin + i - 1] = a[begin + child - 1]
            i = child

        a[begin + i - 1] = temp

    def heapify(begin, end, heapN):
        for i in range(heapN // 2, 0, -1):
            max_heap(i, heapN, begin)

    def heap_sort(begin, end):
        heapN = end - begin
        heapify(begin, end, heapN)

        for i in range(heapN, 0, -1):
            swap(begin, begin + i)
            max_heap(1, i, begin)

    def insertion_sort(left, right):
        for i in range(left, right + 1):
            key = a[i]
            j = i
            while j > left and a[j - 1] > key:
                a[j] = a[j - 1]
                j -= 1
            a[j] = key

    def find_pivot(a1, b1, c1):
        max_val = max(a[a1], a[b1], a[c1])
        min_val = min(a[a1], a[b1], a[c1])
        median = max_val ^ min_val ^ a[a1] ^ a[b1] ^ a[c1]

        if median == a[a1]:
            return a1
        if median == a[b1]:
            return b1
        return c1

    def partition(low, high):
        pivot = a[high]
        i = low - 1

        for j in range(low, high):
            if a[j] <= pivot:
                i += 1
                swap(i, j)

        swap(i + 1, high)
        return i + 1

    def sort_util(begin, end, depth_limit):
        if end - begin > 16:
            if depth_limit == 0:
                heap_sort(begin, end)
                return

            depth_limit -= 1
            pivot = find_pivot(
                begin,
                begin + ((end - begin) // 2) + 1,
                end
            )
            swap(pivot, end)

            p = partition(begin, end)
            sort_util(begin, p - 1, depth_limit)
            sort_util(p + 1, end, depth_limit)
        else:
            insertion_sort(begin, end)

    if n > 1:
        depth_limit = int(2 * math.floor(math.log(n, 2)))
        sort_util(0, n - 1, depth_limit)

    return a

def measure_time(func_sort: Callable,data:list[int]) -> float:
    cur = time.time()
    func_sort(data)
    return round(time.time() - cur, 3)


def perform_tests() -> None:
    data_sizes = [100, 1000, 10000]
    sorting_functions = [bubble_sort, intro_sort, merge_sort, quick_sort, tim_sort, intro_sort, python_sort]
    for size in data_sizes:
        print(f"{size}: ", end="")
        data = get_data(size)
        for sorting_function in sorting_functions:
            elapsed_time = measure_time(sorting_function,data.copy())
            print(f"{elapsed_time}", end=", ")
        print()


if __name__ == '__main__':
    perform_tests()