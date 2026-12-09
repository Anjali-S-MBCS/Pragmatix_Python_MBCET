
def countDigits(num):
    count=0
    if num<10:
        return 1
        
    temp=num
    while temp>0:
        digit=temp%10
        temp = temp//10

        if num%digit==0:
            count+=1
    return count

print(countDigits(121))
