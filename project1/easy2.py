try:
    num = int(input("Enter a number: "))

    if num % 2 == 0:
        print(f"The number {num} is even")
    else:
        print(f"The number {num} is odd")


except ValueError:    print("Please enter a valid integer")