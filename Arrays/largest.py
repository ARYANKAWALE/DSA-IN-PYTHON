# nums = [-7, -3, -12, -5, -19, -2]
# largest = nums[0]
# for i in nums:
#      if i > largest:
#          largest = i
# print(largest)

nums = [7, 9, 12]
largest = nums[0]
secondLargest = float('-inf')
for i in nums:
    if i > largest:
        secondLargest = largest
        largest = i
    elif secondLargest < i < largest:
        secondLargest = i
print(largest)
print(secondLargest)
 