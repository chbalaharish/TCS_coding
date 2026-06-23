n=int(input())
board=list(map(int,input().split()))
student=[]
x=[]
count=0
i=1
for i in range(1,n+1):
    student.append(i)
x=student.copy()

while True:
    temp=[0]*n

    for i in range(n):
        temp[board[i]-1]=student[i]
    student=temp
    count+=1
    if student==x:
        break
print(count)
