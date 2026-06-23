n=int(input())
m=list(map(int,input().split()))
D=int(input())
Fine=int(input())
count=0
if D%2==0:
    for i in m:
        if i%2!=0:
            count+=1
else:
    for i in m:
        if i%2==0:
          count+=1
total_fine=Fine*count
print(total_fine)
