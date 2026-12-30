def factorial(n):
    result = 1

    for i in range(1, n + 1):
        result = result * i

    return result


if __name__ == "__main__":
    print(factorial(5))  # 120
    print(factorial(4))  # 24
    print(factorial(0))  # 1
