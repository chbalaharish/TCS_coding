n=int(input())
m=list(map(int,input().split()))
zeros=0
ones=0
twos=0
result=[]
for i in m:
    if i==0:
        zeros+=1
    elif i==1:
        ones+=1
    elif i==2:
        twos+=1
for j in range(zeros):
    result.append(0)
for j in range(ones):
    result.append(1)
for j in range(twos):
    result.append(2)
print(*result)
    
