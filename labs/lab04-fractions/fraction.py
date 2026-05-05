#Nathan Todd
#CSC-231 Section  001
class Fraction:

    def __init__(self, numerator = 0, denominator = 0):
        if denominator <= 0:

            raise ValueError("Denominator cannot less than or equal to zero")

        self.numerator = numerator

        self.denominator = denominator

        self.reduce()

    def getNumerator(self):

        return self.numerator

    def getDenominator(self):

        return self.denominator

    def setNumerator(self, numerator):

        self.numerator = numerator

    def setDenominator(self, denominator):

        if denominator <= 0:

            raise ValueError("Denominator must be greater than 0")
        self.denominator = denominator

        self.reduce()

    def __neg__(self):

        return Fraction(-self.numerator, self.denominator)

    def reduce(self):

        gcd = self.__calcGCD(self.numerator, self.denominator)

        self.numerator //= gcd

        self.denominator //= gcd

        return self

    def __calcGCD(self, m, n):
        while m % n != 0:
            oldm = m
            oldn = n
            m = oldn
            n = oldm % oldn

        return n


    def __add__(self, otherfrac):

        new_num = self.numerator * otherfrac.denominator + otherfrac.numerator * self.denominator

        new_denom = self.denominator * otherfrac.denominator

        return Fraction(new_num, new_denom)

    def __sub__(self,otherfrac):

        new_num = self.numerator * otherfrac.denominator - otherfrac.numerator * self.denominator

        new_denom = self.denominator * otherfrac.denominator

        return Fraction(new_num, new_denom)

    def __mul__(self, other):

        new_num = self.numerator * other.numerator

        new_den = self.denominator * other.denominator

        return Fraction(new_num, new_den)

    def __truediv__(self, other):

        if other.numerator == 0:

            raise ZeroDivisionError("Cannot divide by zero fraction")

        new_num = self.numerator * other.denominator

        new_den = self.denominator * other.numerator

        if new_den <= 0:

            raise ValueError("Denominator must be positive")

        return Fraction(new_num, new_den)

    def __eq__(self, other):
        return (self.numerator * other.denominator == other.numerator * self.denominator)

    def __ne__(self, other):
        return not self == other

    def __lt__(self, other):
        return (self.numerator * other.denominator < other.numerator * self.denominator)

    def __le__(self, other):
        return (self.numerator * other.denominator <= other.numerator * self.denominator)

    def __gt__(self, other):
        return (self.numerator * other.denominator > other.numerator * self.denominator)

    def __ge__(self, other):
        return (self.numerator * other.denominator >= other.numerator * self.denominator)

    def __str__(self):

        return f"{self.numerator}/{self.denominator}"



if __name__ == "__main__":
    
    # You may comment out the calls to the test_xxx() functions to reduce the amount printed to the screen as you work.
    # Uncomment them when you are ready to test.

    from tests import FractionTests
    import sys
    suite = FractionTests(sys.modules[__name__])
    suite.test_01_constructor_basic()
    suite.test_02_constructor_negative_numerator()
    suite.test_03_constructor_denom_zero_error()
    suite.test_04_constructor_denom_negative_error()
    suite.test_05_reduce_basic()
    suite.test_06_reduce_negative()
    suite.test_07_addition_simple()
    suite.test_08_subtraction()
    suite.test_09_multiplication()
    suite.test_10_division()
    suite.test_11_equality_true_unreduced()
    suite.test_12_equality_false()
    suite.test_13_greater_than()
    suite.test_14_less_than()
    suite.test_15_comparison_equal()