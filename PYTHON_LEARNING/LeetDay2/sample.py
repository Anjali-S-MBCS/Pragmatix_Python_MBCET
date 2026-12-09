l=[1,2,3,6,8,8,8,9]
target=8
def findFirst():
    left=0
    right=len(l)-1
    while left<right:
        mid=(left+right)//2
        if l[mid]==target:
            ans=mid
            right=mid-1
        elif l[mid]<target:
            left=mid+1
        else:
            right=mid-1       
                
    return ans
def findLast():
    left=0
    right=len(l)-1
    while left<right:
        mid=(left+right)//2
        if l[mid]==target:
            ans=mid
            left=mid+1
        elif l[mid]<target:
            left=mid+1
        else:
            right=mid-1       
                
    return ans
    
return [findFirst(), findLast()]

print(n)
print(m)
