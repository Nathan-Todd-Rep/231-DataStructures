# Nathan Todd
# CSC 231, Section 001


def compute_stats(filename):
    with open(filename, "r") as file:
        num_list = []
        running_total = 0

        for line in file:
            num = int(line)
            running_total += num
            num_list.append(num)

        sorted_list = sorted(num_list)
        half = len(sorted_list) // 2

        print(f"Count: {len(num_list)}")
        print(f"Average: {running_total / len(num_list)}")
        print(f"Min: {sorted_list[0]}")
        print(f"Max: {sorted_list[-1]}")

        if len(sorted_list) % 2 == 0:
            median = (sorted_list[half] + sorted_list[half - 1]) / 2
        else:
            median = sorted_list[half]

        print(f"Median: {median}")


if __name__ == "__main__":
    from tests import ComputeStatsTests
    import sys
    suite = ComputeStatsTests(sys.modules[__name__])
    suite.test_01_numbers("numbers.txt")
    suite.test_02_numbers2("numbers2.txt")
    suite.test_03_numbers6("numbers6.txt")
    suite.test_04_numbers7("numbers7.txt")
