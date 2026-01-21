"""
File Name: linear_search.py

Purpose:
--------
This file contains the implementation of the Linear Search algorithm.
Linear Search is the simplest searching technique where each element
of the list is checked one by one until the target value is found
or the list ends.

It works on both sorted and unsorted data.

Time Complexity:
----------------
Best Case:    O(1)
Worst Case:   O(n)

Space Complexity:
-----------------
O(1)
"""


def linear_search(arr, target):
    # Traverse through each element in the array
    for index in range(len(arr)):
        # Check if the current element matches the target
        if arr[index] == target:
            # Return the index if target is found
            return index

    # Return -1 if the target is not found
    return -1


# ------------------ Example Usage ------------------

# Sample array (can be unsorted)
data = [23, 45, 12, 67, 34, 89, 10]

# Element to search
key = 67

print("Array:", data)
print("Target:", key)

# Call linear search function
result = linear_search(data, key)

# Check the result
if result != -1:
    print("Element found at index:", result)
else:
    print("Element not found")
