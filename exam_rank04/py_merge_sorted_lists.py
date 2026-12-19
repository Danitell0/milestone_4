# Version 1 (0.54s)
def merge_sorted_lists(lists: list[list[int]]) -> list[int]:
    if not lists:
        return []

    new_list = []
    for lst in lists:
        new_list.extend(lst)

    n = len(new_list)
    for i in range(n):
        for j in range(n - i - 1):
            if new_list[j] > new_list[j + 1]:
                new_list[j], new_list[j + 1] = new_list[j + 1], new_list[j]
    return new_list

# Version 2 (0.003s)

def merge_two(a: list[int], b: list[int]) -> list[int]:
    i = j = 0
    merged = []
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            merged.append(a[i])
            i += 1
        else:
            merged.append(b[j])
            j += 1
    merged.extend(a[i:])
    merged.extend(b[j:])
    return merged

def merge_sorted_lists_v2(lists: list[list[int]]) -> list[int]:
    result = []
    for lst in lists:
        result = merge_two(result, lst)
    return result

if __name__ == "__main__":
    print(merge_sorted_lists_v2([[1, 3, 5], [2, 4, 6]]))  # Expected: [1, 2, 3, 4, 5, 6]
    print(merge_sorted_lists_v2([[1, 5, 9], [2, 3, 8], [4, 6, 7]]))  # Expected: [1, 2, 3, 4, 5, 6, 7, 8, 9]
    print(merge_sorted_lists_v2([[5], [1, 3], [2, 4]]))  # Expected: [1, 2, 3, 4, 5]
    print(merge_sorted_lists_v2([[1, 1, 2], [2, 3, 3]]))  # Expected: [1, 1, 2, 2, 3, 3]
    print(merge_sorted_lists_v2([[], [1, 2, 3]]))  # Expected: [1, 2, 3]
    print(merge_sorted_lists_v2([[]]))  # Expected: []
    print(merge_sorted_lists_v2([[-5, -1, 0], [-3, 2, 4]]))  # Expected: [-5, -3, -1, 0, 2, 4]
    print(merge_sorted_lists_v2([[10], [10], [10]]))  # Expected: [10, 10, 10]
