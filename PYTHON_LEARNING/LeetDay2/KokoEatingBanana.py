# BINARY SEARCH PROBLEM- DIVIDE AND CONQUER

# #b=[3,6,7,11]
b=[5, 10]
h=10
m=1
M=max(b)

while(m<M):
    mid=(m+M)//2  # speed
    hcnt=0
    for numban in b:
        if mid>=numban:
            hcnt+=1
        else:
            hcnt+= (numban+mid-1)//mid  #ceil formula
    if hcnt==h:
        break
    elif hcnt>h:
        m=mid+1
    else:
        M=mid-1
print("Minimum speed of eating:", mid)        