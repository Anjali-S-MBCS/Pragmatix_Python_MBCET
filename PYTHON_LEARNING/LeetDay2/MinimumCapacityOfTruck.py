# BINARY SEARCH PROBLEM- DIVIDE AND CONQUER

w=[1,2,3,4,5,6,7,8,9,10]
d=5
m=max(w)
M=sum(w)

while(m<M):
    mid=(m+M)//2  # capacity
    dcnt=0
    for weights in w:
        if mid>=weights:
            dcnt+=1
        else:
            dcnt+=(weights+mid-1)//mid  #ceil formula
    if dcnt==d:
        break
    elif dcnt>d:
        m=mid+1
    else:
        M=mid-1
print("Minimum capacity of truck:", mid)        