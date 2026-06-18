import random

def binary_search(sorted_list, target):
    low = 0
    high = len(sorted_list) - 1

    while low <= high:
        mid = (low + high) // 2
        guess = sorted_list[mid]

        if guess == target:
            return mid
        if guess > target:
            high = mid - 1
        else:
            low = mid + 1
    return -1

random_list = sorted([random.randint(1, 500) for _ in range(100)])

print("--- Отсортированный список (100 элементов) ---")
print(random_list)
print("\n--- Результаты бинарного поиска ---")

targets_to_search = [random_list[0], random_list[50], 999, -5]

for target in targets_to_search:
    index = binary_search(random_list, target)
    if index != -1:
        print(f"Элемент {target:<3} -> НАЙДЕН. Индекс в списке: {index}")
    else:
        print(f"Элемент {target:<3} -> НЕ НАЙДЕН. Результат: {index}")
