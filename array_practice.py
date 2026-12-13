# What is an Array?
# An array is simply a collection of elements stored in sequence

# For example
array1 = [0, 1, 2, 3, 4, 5]

print(array1[2])
print(array1[4])

array2 = [10, 20, 30, 40, 60]

# Exercise 1: visit every element
# Create loop to interate thru the array, print each value
for num in array2:
    print(num)

# Exercise 2: Sum the array
total = 0

for num in array1:
    total += num

print(total)

# Exercise 3: Find Min/Max of array
array3 = [0, 3, 2, 4, 1, 7]

min = array3[0]
max = array3[0]


for num in array3:
    # Find max
    if num > max:
        max = num

    # Find min
    if num < min:
        min = num

print("Maximum:", max)
print("Minimum:", min)

# Exercise 3: Find Mean, Median, Mode

# Exercise 4: Counting Even/Odd

# Exercise 5: Frequency Counting/Duplicates

# Exercise 6: Reverse Array

# Exercise 6: Two Pointers

# Exercise : Frequencey Map

# Exercise : 2nd largest, 2nd smallest

# Exercise 7: Sliding Window

# Exercise : Two sum

# Exercise : Adding/Multiplying 2 arrays together