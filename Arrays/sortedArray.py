nums = [1,2,3,4,5]
left = nums[0]
is_sorted = True
for i in nums:
    if i < left:
        is_sorted = False
        break
    left = i
print(is_sorted)