import time
import random
import matplotlib.pyplot as plt

def linear_search(lst, target):
    for i in range(len(lst)):
        if lst[i] == target:
            return i
    return -1

def binary_search(lst, target):
    low = 0
    high = len(lst) - 1
    while low <= high:
        mid = (low + high) // 2
        if lst[mid] == target:
            return mid
        elif lst[mid] > target:
            high = mid - 1
        else:
            low = mid + 1
    return -1

sizes = [100, 500, 1000, 5000, 10000, 20000, 50000]
linear_times = []
binary_times = []

# 4. قياس الوقت الفعلي لكل خوارزمية
for size in sizes:
    test_list = sorted([random.randint(1, size * 10) for _ in range(size)])
    target = -1 
    
    start_time = time.perf_counter()
    linear_search(test_list, target)
    linear_times.append(time.perf_counter() - start_time)
    
    start_time = time.perf_counter()
    binary_search(test_list, target)
    binary_times.append(time.perf_counter() - start_time)

plt.figure(figsize=(8, 5))
plt.plot(sizes, linear_times, marker='o', color='#d62728', label='Linear Search O(n)')
plt.plot(sizes, binary_times, marker='s', color='#1f77b4', linestyle='--', label='Binary Search O(log n)')

plt.title('Execution Time: Linear vs Binary Search', fontsize=12, fontweight='bold')
plt.xlabel('List Size (n)')
plt.ylabel('Time (Seconds)')
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend()

plt.tight_layout()
plt.show()
