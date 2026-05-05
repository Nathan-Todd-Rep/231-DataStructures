# Nathan Todd
# CSC 231, Section 001


def sequential_search(list, target):
    for i in range(len(list)):
        if list[i] == target:
            return (True, i)
    return (False, None)


def smart_sequential_search(list, target):
    for item in list:
        if not isinstance(item, (int, float)):
            raise ValueError(f"Please enter number-values only, not: {type(item).__name__}")

    for i in range(len(list)):
        if list[i] == target:
            return (True, i)
        elif list[i] > target:
            return (False, None)
    return (False, None)


def binary_search(list, target):
    for item in list:
        if not isinstance(item, (int, float)):
            raise ValueError(f"Please enter number-values only, not:  {type(item).__name__}")

    low = 0
    high = len(list) - 1

    while low <= high:
        mid = (low + high) // 2
        if list[mid] == target:
            return (True, mid)
        elif list[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return (False, None)


if __name__ == "__main__":
    print()
    print("Sequential search")
    print()
    unsorted = [11, 23, 58, 31, 56, 77, 43, 12, 65, 19]
    print(f"List: {unsorted}")
    print(f"31:  {sequential_search(unsorted, 31)}")
    print(f"77:  {sequential_search(unsorted, 77)}")
    print(f"100: {sequential_search(unsorted, 100)}")
    print(f"[]:   {sequential_search([], 5)}")

    print()
    print("Smart sequential search")
    print()
    sorted_list = [1, 4, 5, 23, 31, 56, 57, 71, 105]
    print(f"List: {sorted_list}")
    print(f"31:  {smart_sequential_search(sorted_list, 31)}")
    print(f"1:   {smart_sequential_search(sorted_list, 1)}")
    print(f"105: {smart_sequential_search(sorted_list, 105)}")
    print(f"6:   {smart_sequential_search(sorted_list, 6)}")
    print(f"200: {smart_sequential_search(sorted_list, 200)}")

    print("\nTrying now with a mixed list:")
    try:
        smart_sequential_search([1, "a", 3], 1)
    except ValueError as e:
        print(f" Error encountered: {e}")

    print()
    print("Binary search")
    print()
    binary_list = [1, 2, 3, 5, 8, 13, 21, 34]
    print(f"List: {binary_list}")
    print(f"5:   {binary_search(binary_list, 5)}")
    print(f"1:   {binary_search(binary_list, 1)}")
    print(f"34:  {binary_search(binary_list, 34)}")
    print(f"6:   {binary_search(binary_list, 6)}")
    print(f"100: {binary_search(binary_list, 100)}")

    print("\nTrying now with a mixed list::")
    try:
        binary_search([1, "a", 3], 1)
    except ValueError as e:
        print(f" Error encountered: {e}")

    from tests import SearchTests
    import sys
    suite = SearchTests(sys.modules[__name__])
    suite.test_01_sequential_found()
    suite.test_02_sequential_not_found()
    suite.test_03_smart_found()
    suite.test_04_smart_not_found()
    suite.test_05_smart_type_error()
    suite.test_06_binary_found()
    suite.test_07_binary_not_found()
    suite.test_08_binary_type_error()
