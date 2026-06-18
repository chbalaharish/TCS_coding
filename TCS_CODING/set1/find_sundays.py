n=input()
m=int(input())
count=0
week={
        "monday":1,
        "tuesday":2,
        "wednesday":3,
        "thursday":4,
        "friday":5,
        "saturday":6,
        "sunday":7
}
remaining=7-week[n]
if remaining>m:
    print(0)
else:
    if remaining==0:
        print((m-1)//7+1)
    else:
        count=1
        final=m-remaining
        last=final//7
        finall=count+last
        print(int(finall))
