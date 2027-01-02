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

smallest = array3[0]
largest = array3[0]


for num in array3:
    # Find max
    if num > largest:
        largest = num

    # Find min
    if num < smallest:
        smallest = num

print("Maximum:", largest)
print("Minimum:", smallest)

# Exercise 3: Find Mean, Median, Mode
array4 = [1, 4, 5, 8, 10, 8, 4]

total4 = 0
count4 = 0

# Mean
for num in array4:
    total4 += num
    count4 += 1

mean = total4 / count4

print("Mean:", mean)

# Median
sorted_array = sorted(array4)
median = sorted_array[len(sorted_array) // 2]

print("Median:", median)

# Median of a list
list = [0, 2, 4, 5, 10, 8, 2, 7, 5, 2]

sorted_list = sorted(list)
count = len(sorted_list)
print("Count:", count)
middle = count // 2

if count % 2 == 1:
    median2 = sorted_list[middle]
else: 
    median2 = (sorted_list[middle - 1] + sorted_list[middle]) / 2

print(sorted_list)
print("Median:", median2)

# Mode
array5 = [1,5,6,3,3,4,2,8,7,10]
freq= {}
for num in array5:
    freq[num] = freq.get(num, 0) + 1

mode = max(freq, key=freq.get)

print("Mode:", mode)


# Exercise 4: Counting Even/Odd
array6 = [2, 3, 5, 6, 2, 6, 8, 12]

even = 0
odd = 0

for num in array6:
    if num % 2 == 0:
        even += 1
    else:
        odd += 1
print("Even:", even)
print("Odd:", odd)

# Exercise 5: Frequency Counting/Duplicates
array7 = [1, 3, 3, 3, 4, 4, 5]

freq7 = {}
for num in array7:
    freq7[num] = freq7.get(num, 0) + 1

print("Frequency:", freq7)

# Exercise 6: Reverse Array
array8 = [1, 2, 3, 4, 5]
reversed_array = array8[::-1]

print("Reversed Array:", reversed_array)    


# Exercise 6: Two Pointers
array9 = [1, 2, 3, 4, 5]
left = 0
right = len(array9) - 1

while left < right:
    array9[left], array9[right] = array9[right], array9[left]
    left += 1
    right -= 1
print("Reversed Array:", array9)

# Exercise 6a: Two Pointers Exercise
invoices = [85, 120, 200, 275, 340, 410]
deposit = 475

left = 0
right = len(invoices) - 1
found = False

while left < right:
    total = invoices[left] + invoices[right]

    if total == deposit:
        print("Invoices that match the deposit:", invoices[left], "and", invoices[right])
        found = True
        break
    elif total < deposit:
        left += 1
    else:
        right -= 1

if not found:
    print("No pair matches the deposit")

# Exercise : Frequencey Map
array10 = [2, 5, 3, 2, 6, 7, 10]
freq10 = {}

for num in array10:
    freq10[num] = freq10.get(num, 0) + 1

print("Frequency:", freq10)

for key, count in freq10.items():
    print(key, ":", count)


# Exercise : 2nd largest, 2nd smallest
array11 = [-5, 6, 2, 7, -2, 0, 10]
sorted_array11 = sorted(array11)

print("2nd largest:", sorted_array11[-2])
print("2nd smallest:", sorted_array11[1])


# Exercise 7: Sliding Window

# Exercise : Two sum

# Exercise : Adding/Multiplying 2 arrays together