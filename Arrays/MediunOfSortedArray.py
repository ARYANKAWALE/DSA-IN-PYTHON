nums1 =[1,3]
nums2 = [2]
merged = nums1 + nums2
merged.sort()
total_len = len(merged)
if total_len % 2 == 1:
    print( float(merged[total_len // 2]))
else:
    middle1 = merged[total_len // 2]
    middle2 = merged[(total_len // 2) - 1]
    print(middle1 + middle2) / 2.0