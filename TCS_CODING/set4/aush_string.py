n=int(input())
a=list(input().strip())
b=list(input().strip())
count=0
for i in range(n):
    if a[i]==b[i]:
        continue
    elif ord(a[i])>ord(b[i]):
        a[i]=b[i]
        count+=1
    else:
        print(-1)
        exit
print(count)



    
    