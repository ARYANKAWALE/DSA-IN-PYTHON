nums = [1,1,2,2,2,3]
deletions = 0
prev = None

for num in nums:
    if prev == num:
        deletions += 1
    else:
        prev = num

print(deletions)