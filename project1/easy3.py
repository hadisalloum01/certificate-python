# Define a function that takes a list of numbers as input
def get_first_and_last(input_list):
    # Check if the list is empty
    if not input_list:
        return None, None
    # Return the first and last elements of the list
    return input_list[0], input_list[-1]

a = [7, 3, 5, 9, 4, 2, 8]

new_list = get_first_and_last(a)
print(f"Original list: {a}")
print(f"New list with first and last elements: {new_list}")