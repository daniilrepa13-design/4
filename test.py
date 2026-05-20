import random
import time

from bubble_sort import bubble_sort
from quick_sort import quick_sort


def test_sort(sort_function, arr):

    start = time.perf_counter()

    sort_function(arr.copy())

    end = time.perf_counter()

    return end - start


small_array = [random.randint(1, 1000) for _ in range(1000)]

large_array = [random.randint(1, 1000) for _ in range(10000)]


print("Bubble Sort small:")
print(test_sort(bubble_sort, small_array))

print("Quick Sort small:")
print(test_sort(quick_sort, small_array))

print("Bubble Sort large:")
print(test_sort(bubble_sort, large_array))

print("Quick Sort large:")
print(test_sort(quick_sort, large_array))