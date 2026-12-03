def partition (items, low, high):
    pivot = items[(low+high) // 2]

    left_pos = low - 1
    right_pos = high + 1

    while True:
        left_pos += 1
        while items[left_pos] < pivot:
            left_pos += 1

        right_pos -= 1
        while items[right_pos] > pivot:
            right_pos -= 1

        if left_pos >= right_pos:
            return right_pos

        items[left_pos], items[right_pos] = items[right_pos], items[left_pos]

def quick_sort(items, low=0, high=None):
    if high is None:
        high = len(items) - 1
    if low < high:
        split = partition(items, low, high)
        quick_sort(items, low, split)
        quick_sort(items, split+1, high)


import random; data = [random.randint(0, 1000) for _ in range(100)]
print("unsorted data:", data)
quick_sort(data)
print("\nsorted data: ", data)



