nums = [1,3,0,0,5,0,3]
fast = 0
slow = 0

while fast < len(nums):
    if nums[fast] != 0:
        nums[slow], nums[fast] = nums[fast], nums[slow]
        slow += 1
    fast += 1
print(nums)