# Create a set called fruits containing 'apple', 'banana', 'apple', 'cherry'. Then print it.
my_fruits = {"apple","banana","apple","cherry"}
fruits = set(my_fruits)
print(fruits)

#Which method would you use to add an element to a set?
numbers = {1, 2, 3}
# Add 4 here
numbers.add(4)
#Now remove 2 from numbers. What methods can you use, and what’s the difference between them?
numbers.remove(2)  # This will raise a KeyError if 2 is not found
numbers.pop()  # This removes and returns an arbitrary element from the set
numbers.discard(2)  # This will not raise an error if 2 is not found

#Set operations
a = {1, 2, 3}
b = {3, 4, 5}
#Union
unique = a.union(b)
#intersection
common = a.intersection(b)
#difference
diff = a.difference(b)
diff2 = b.difference(a)
#symmetric difference
sym_diff = a.symmetric_difference(b)

# Part 4: Membership and loops
# Question:
# How can you check if 3 is in a set? Write a one-line if statement.
if 3 in a:
    print("3 is in the set a")

# Practice:Loop through the set {10, 20, 30} and print each number multiplied by 2.
for num in {10, 20, 30}:
    print(num * 2)
    
# Write a function remove_duplicates(nums) that returns a list with duplicates removed but keeps the original order.
# You have a list of numbers:
# seen only tracks what’s been encountered.
# results maintains the order of elements as they appeared in the original list.

# If we just returned list(seen), the order could be random because sets are unordered.
nums = [1, 2, 2, 3, 4, 4, 5]
def remove_duplicates(nums):
    seen = set()
    results= []
    for num in nums:
        if num not in seen:
            results.append(num)
            seen.add(num)
    return results
print(remove_duplicates(nums))  # Output: [1, 2, 3, 4, 5]
            