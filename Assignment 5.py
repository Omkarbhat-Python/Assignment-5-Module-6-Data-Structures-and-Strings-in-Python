#Task 1: Create the dictionary of Student marks.
# Step 1: Create a dictionary of student names and their marks
student_marks = {
    "Rakesh": 85,
    "Arun": 78,
    "Charlie": 92,
    "Dinesh": 88,
    "Ethiraj": 76,
    "Abhilash":96,
    "Ramya":66
}

# Step 2: Ask the user to input a student's name
name = input("Enter the student's name: ")

# Step 3 & 4: Retrieve and display marks or show a message if not found
if name in student_marks:
    print(f"{name}'s marks: {student_marks[name]}")
else:
    print(f"Sorry, no records found for '{name}'.")

#Task 2: Demonstrate List Slicing
# Step 1: Create a list of numbers from 1 to 10
numbers = list(range(1,11))

# Step 2: Extract the first five elements
first_five = numbers[:5]

# Step 3: Reverse the extracted elements
reversed_five = first_five[::-1]

# Step 4: Print both lists
print("Extracted list:", first_five)
print("Reversed list:", reversed_five)