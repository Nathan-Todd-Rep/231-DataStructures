#Nathan Todd
#CSC-231 Section 001

from measure import FootMeasure

def main():
    

    print("Creating FootMeasure Objects...\n")


    m1 = FootMeasure()
    m2 = FootMeasure(feet = 5)
    m3 = FootMeasure(feet=5, inches=8)
    m4 = FootMeasure(inches=68)

    print("m1 =", m1)

    print("m2 =", m2)

    print("m3 =", m3)

    print("m4 =", m4,"\n")


    print("Testing Addition...\n")


    total1 = (m1 + m2)
    total2 = (m3 + m4)

    print(m1, "+", m2, "=", total1)

    print(m3, "+", m4, "=", total2)


    print("\nTesting Boolean Operators...\n")


    print(m3, "==", m4, ":", m3 == m4)

    print(m3, "!=", m4, ":", m3 != m4)

    print(m3, ">", m2, ":", m3 > m2)

    print(m2, "<", m3, ":", m2 < m3)

    print(m3, ">=", m4, ":", m3 >= m4)

    print(m2, "<=", m3, ":", m2 <= m3)

if __name__ == "__main__":
    main()