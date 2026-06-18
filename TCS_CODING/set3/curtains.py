n=input()
m=int(input())
maximum=0
count=0
for i in range(0,len(n),m):
    box=n[i:i+m]
    count=box.count("a")
    if count > maximum:
        maximum=count
print(maximum)  