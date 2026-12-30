def greatest_of_three(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c


if __name__ == "__main__":
    print(greatest_of_three(10, 3, 2))    # 10
    print(greatest_of_three(-4, -3, -2))  # -2
    print(greatest_of_three(5, 5, 2))     # 5
