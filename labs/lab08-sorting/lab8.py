# Nathan Todd
# CSC 231, Section 001


def bubble_sort(array):
    n = len(array)
    passes_remaining = n - 1

    for i in range(0, passes_remaining):
        for j in range(0, passes_remaining):
            if array[j + 1] < array[j]:
                array[j], array[j + 1] = array[j + 1], array[j]

    return array


def selection_sort(array):
    n = len(array)
    fill_slot = len(array) - 1

    for i in range(n, 1, -1):
        max_pos = 0
        for j in range(i, fill_slot):
            if array[max_pos] < array[j]:
                max_pos = j
        array[max_pos], array[fill_slot] = array[fill_slot], array[max_pos]

    return array


def insertion_sort(array):
    n = len(array)

    for i in range(0, n):
        next_element = array[i]
        pos = i
        while pos > 0 and array[pos - 1] > next_element:
            array[pos] = array[pos - 1]
            pos -= 1
        array[pos] = next_element

    return array


def merge_sort(array):
    n = len(array)
    if n <= 1:
        return array
    else:
        mid = int(n / 2)
        left = merge_sort(array[0:mid])
        right = merge_sort(array[mid:n])
        i = 0
        j = 0
        k = 0
        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                array[k] = left[i]
                i += 1
            else:
                array[k] = right[j]
                j += 1
            k += 1
        while i < len(left):
            array[k] = left[i]
            i += 1
            k += 1
        while j < len(right):
            array[k] = right[j]
            j += 1
            k += 1

        return array


def quick_sort(array):
    quick_sort_helper(array, 0, len(array) - 1)
    return array


def quick_sort_helper(array, first, last):
    if first < last:
        splitpoint = partition(array, first, last)
        quick_sort_helper(array, first, splitpoint - 1)
        quick_sort_helper(array, splitpoint + 1, last)


def partition(array, first, last):
    pivotvalue = array[first]
    leftmark = first + 1
    rightmark = last
    done = False

    while not done:
        while leftmark <= rightmark and array[leftmark] <= pivotvalue:
            leftmark += 1
        while array[rightmark] >= pivotvalue and rightmark >= leftmark:
            rightmark -= 1

        if rightmark < leftmark:
            done = True
        else:
            array[leftmark], array[rightmark] = array[rightmark], array[leftmark]

    array[first], array[rightmark] = array[rightmark], array[first]
    return rightmark


if __name__ == "__main__":
    demo = [16, 14, 5, 135, 553, 67, 49]
    print("Array before sorting:", demo)
    print("Bubble sort:   ", bubble_sort(demo[:]))
    print("Selection sort:", selection_sort(demo[:]))
    print("Insertion sort:", insertion_sort(demo[:]))
    print("Merge sort:    ", merge_sort(demo[:]))
    print("Quick sort:    ", quick_sort(demo[:]))

    from tests import SortingTests
    import sys
    suite = SortingTests(sys.modules[__name__])
    #suite.test_01_bubble_basic()
    #suite.test_02_bubble_edge_cases()
    #suite.test_03_selection_basic()
    #suite.test_04_selection_edge_cases()
    #suite.test_05_insertion_basic()
    #suite.test_06_insertion_edge_cases()
    #suite.test_07_merge_basic()
    #suite.test_08_merge_edge_cases()
    #suite.test_09_quick_basic()
    #suite.test_10_quick_edge_cases()
