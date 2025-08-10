def is_number_in_list(list, number):

    for item in list:
        if item == number:
            return True
        elif item > number:
            return False
    return False

my_list = [1, 3, 5, 7, 9]

num1 = 8
result1 = is_number_in_list(my_list, num1)
print(f"Is {num1} in the list? {result1}")

num2 = 5
result2 = is_number_in_list(my_list, num2)
print(f"Is {num2} in the list? {result2}")

num3 = 1 
result3 = is_number_in_list(my_list, num3) 
print(f"Is {num3} in the list? {result3}")

num4 = 98
result4 = is_number_in_list(my_list, num4)
print(f"Is {num4} in the list? {result4}")