#Nathan Todd
#CSC-231 Section 001

from fraction import Fraction



def main():
    print("Creation")
    f1 = Fraction(3, 9)
    f2 = Fraction(1, 2)
    print("f1 =", f1)
    print("f2 =", f2)

    print("\nGetters")
    print("f1 numerator:", f1.getNumerator())
    print("f1 denominator:", f1.getDenominator())

    print("\nSetters")
    f1.setNumerator(10)
    f1.setDenominator(20)
    print("After setting f1 to 10/20 ->", f1)

    print("\nNegations")
    print("-f1 =", -f1)

    print("\nAddition")
    print(f"{f1} + {f2} =", f1 + f2)

    print("\nSubtraction")
    print(f"{f1} - {f2} =", f1 - f2)

    print("\nMultiplication")
    print(f"{f1} * {f2} =", f1 * f2)

    print("\nDivision")
    print(f"{f1} / {f2} =", f1 / f2)

    print("\nComparisons")
    print(f"{f1} == {f2} :", f1 == f2)
    print(f"{f1} != {f2} :", f1 != f2)
    print(f"{f1} < {f2}  :", f1 < f2)
    print(f"{f1} <= {f2} :", f1 <= f2)
    print(f"{f1} > {f2}  :", f1 > f2)
    print(f"{f1} >= {f2} :", f1 >= f2)

    print("\nEqual Fractions")
    a = Fraction(2, 4)
    b = Fraction(1, 2)
    print(f"{a} == {b} :", a == b)


if __name__ == "__main__":
    main()