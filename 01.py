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



my_list = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]

target_element = 23
result = binary_search(my_list, target_element)

if result != -1:
    print(f"Элемент найден. Индекс элемента: {result}")
else:
    print("Элемент не найден в списке (-1)")
