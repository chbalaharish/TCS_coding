n = int(input())
temp = n
bits = 0
while temp > 0:
    bits += 1
    temp //= 2
mask = (1 << bits) - 1
result = n ^ mask
print(result)