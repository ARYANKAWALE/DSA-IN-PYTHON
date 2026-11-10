arr = [1,2,3,5,6]
left = 0
right = len(arr) - 1
target = 4
# arr.sort()
while left <= right:
    mid = (left + right) // 2
    if arr[mid] == target:
        print(mid)
        break
    elif arr[mid] < target:
        left = mid + 1
    else:
        right = mid - 1
print(left)