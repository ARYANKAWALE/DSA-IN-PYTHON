digits = [1,0,2,0,0,3]
last = len(digits) - 1

while last >= 0:
    if digits[last] < 9:
        digits[last] += 1
        break
    else:
        digits[last] = 0
        last -= 1
if last < 0:
    digits.insert(0, 1)

print(digits)
