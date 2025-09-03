def print_positive_numbers(num_list):
    positive_numbers = [str(num) for num in num_list if num > 0]
    print(' '.join(positive_numbers))

# Example usage
list1 = [12, -7, 5, 64, -14]
list2 = [12, 14, -95, 3]

print("Output for list1:")
print_positive_numbers(list1)
print("Output for list2:")
print_positive_numbers(list2)


Output:

Output for list1:
12 5 64
Output for list2:
12 14 3
