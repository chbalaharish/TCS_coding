n=int(input())
arr = list(map(int, input().split()))
result=[]
for j in arr:
    if j!=0:
        result.append(j)
zero_count=arr.count(0)
for k in range(zero_count):
    result.append(0)
print(*result)