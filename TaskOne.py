import random
import time
import matplotlib.pyplot as plt


def quick_sort(arr):
    arr = arr.copy()
    if len(arr) <= 1:
        return arr
    base = arr[len(arr) // 2]
    left_part = [item for item in arr if item < base]
    middle_part = [item for item in arr if item == base]
    right_part = [item for item in arr if item > base]
    return quick_sort(left_part) + middle_part + quick_sort(right_part)


def merge_sort(arr):
    arr = arr.copy()
    if len(arr) <= 1:
        return arr

    middle_part = len(arr) // 2
    left_part = merge_sort(arr[:middle_part])
    right_part = merge_sort(arr[middle_part:])

    merged = []
    i = 0
    j = 0

    while i < len(left_part) and j < len(right_part):
        if left_part[i] <= right_part[j]:
            merged.append(left_part[i])
            i += 1
        else:
            merged.append(right_part[j])
            j += 1

    while i < len(left_part):
        merged.append(left_part[i])
        i += 1

    while j < len(right_part):
        merged.append(right_part[j])
        j += 1

    return merged


def bubble_sort(arr):
    arr = arr.copy()
    for i in range(len(arr)):
        for j in range(0, len(arr)-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr


def insertion_sort(arr):
    arr = arr.copy()
    for i in range(1, len(arr)):
        current = arr[i]
        j = i
        while j > 0 and arr[j-1] > current:
            arr[j] = arr[j-1]
            j -= 1
        arr[j] = current
    return arr


def selection_sort(arr):
    arr = arr.copy()
    for i in range(len(arr)):
        min_index = i
        for j in range(i+1, len(arr)):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr


def measure_time(sort_func, data):
    start = time.perf_counter()
    sort_func(data.copy())
    return time.perf_counter() - start


sizes = [100, 500, 1000, 5000, 10000]
sorts = [
    ("Quick Sort", quick_sort),
    ("Merge Sort", merge_sort),
    ("Bubble Sort", bubble_sort),
    ("Insertion Sort", insertion_sort),
    ("Selection Sort", selection_sort)
]

results = {name: [] for name, _ in sorts}

for size in sizes:
    data = [random.randint(0, 10000) for _ in range(size)]
    print(f"\nРазмер массива: {size}")
    for name, func in sorts:
        t = measure_time(func, data)
        results[name].append(t)
        print(f"{name}: {t:.4f} сек")

for name, times in results.items():
    plt.plot(sizes, times, marker='o', label=name)

plt.xlabel("Размер массива")
plt.ylabel("Время сортировки (сек)")
plt.title("Сравнение скорости сортировок")
plt.legend()
plt.grid(True)
plt.show()

# Вывод: Quick Sort и Merge Sort больше всего подходят для сортировки больших массивов,
# в то время как Bubble Sort, Insertion Sort и Selection Sort — для малых массивов