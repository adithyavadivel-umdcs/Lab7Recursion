

import os

def main(directory):
    total_files = 0
    for entry in os.scandir(directory): # Loop through each item in the directory
        if entry.is_file(): # If the item is a file, increase the count
            total_files += 1
        elif entry.is_dir(): # If the item is a directory, call main
            total_files += main(entry.path)  # Recursive call for subdirectories
    return total_files

directory = input("Enter a directory path: ")
print("Your chosen directory contains ", main(directory), " files")

main(directory)

# Hint 7-2

def main(n):
    if n <= 1:
        return n
    return n + main(n - 1)

number = int(input("Enter a positive whole number: "))
print("The sum of 1 - ", number, " is ", main(number))
main(number)




def main(numbers):
    if not numbers:
        return 0
    return numbers[0] + main(numbers[1:])

num_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print("List of all Numbers")
print(num_list)
print("Sum of list:", main(num_list))

# Call the main function.
main(num_list)
