n=int(input())
m=list(map(int,input().split()))
prior_element=1
larget_element=m[0]
for i in m:
    if i>larget_element:
        prior_element+=1
print(prior_element)
