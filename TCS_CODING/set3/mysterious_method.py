N=int(input())
R=int(input())
addition=0
while N>0:
    digit=N%10
    addition=addition+digit
    N//=10
multiplication=addition*R
total=0
while multiplication>0:
    dig=multiplication%10
    total=total+dig
    multiplication//=10
print(total)


