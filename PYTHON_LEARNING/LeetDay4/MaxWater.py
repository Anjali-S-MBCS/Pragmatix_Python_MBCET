def maxwater(heights):
    l=0
    r=len(heights)-1
    ma=0
    while l<r:
        w=r-l
        h=min(heights[l], heights[r])
        area=w*h
        ma=max(area, ma)
        if heights[l]<heights[r]:
            l+=1
        else:
            r-=1
    return ma

heights=[1,8,6,2,5,4,8,3,7]
print(maxwater(heights))