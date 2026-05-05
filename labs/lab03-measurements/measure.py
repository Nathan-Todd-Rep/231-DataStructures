# Nathan Todd
# CSC 231, Section 001


class FootMeasure:

    def __init__(self, feet=0, inches=0):
        self.feet = feet + (inches // 12)
        self.inches = inches % 12

    def __add__(self, otherlen):
        totalfeet = self.feet + otherlen.feet
        totalinches = self.inches + otherlen.inches
        return FootMeasure(totalfeet, totalinches)

    def total_inches(self):
        return self.feet * 12 + self.inches

    def __eq__(self, other):
        return self.feet == other.feet and self.inches == other.inches

    def __ne__(self, other):
        return self.total_inches() != other.total_inches()

    def __lt__(self, other):
        return self.total_inches() < other.total_inches()

    def __gt__(self, other):
        return self.total_inches() > other.total_inches()

    def __le__(self, other):
        return self.total_inches() <= other.total_inches()

    def __ge__(self, other):
        return self.total_inches() >= other.total_inches()

    def __str__(self):
        return f"{self.feet} ft. {self.inches} ins."


if __name__ == "__main__":
    from tests import FootMeasureTests
    import sys
    suite = FootMeasureTests(sys.modules[__name__])
    #suite.test_01_zero_measure()
    #suite.test_02_simple_measure()
    #suite.test_03_inches_only()
    #suite.test_04_normalization()
    #suite.test_05_addition_simple()
    #suite.test_06_addition_with_carry()
    #suite.test_07_equality_true()
    #suite.test_08_equality_false()
    #suite.test_09_greater_than()
    #suite.test_10_less_than()
    #suite.test_11_greater_equal_and_less_equal()
