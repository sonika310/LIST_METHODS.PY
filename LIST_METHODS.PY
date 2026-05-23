 1: Create a list of numbers (1 through 10) 
# and use append() to add 11 to the end
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
numbers.append(11)
print("After append(11):", numbers)

 2: Use insert() to place 0 at the beginning (index 0)
numbers.insert(0, 0)
print("After insert(0 at index 0):", numbers)

 3: Use remove() to delete the number 5
numbers.remove(5)

# Print the final updated list to verify changes
print("Final updated list (after removing 5):", numbers)


Expected Output:

After append(11): [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
After insert(0 at index 0): [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
Final updated list (after removing 5): [0, 1, 2, 3, 4, 6, 7, 8, 9, 10, 11]