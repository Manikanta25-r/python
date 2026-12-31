def print_inverted_triangle(n):
    for row in range(n, 0, -1):
        for column in range(row):
            print("*", end="")
        print()


if __name__ == "__main__":
    number = int(input("Enter the size of the pattern: "))
    print_inverted_triangle(number)
