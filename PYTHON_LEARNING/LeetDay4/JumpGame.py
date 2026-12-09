def canJump(nums):  
    n = len(nums)    
    jindex = 0
    max_reach = 0
    
    while jindex <= max_reach and jindex < n - 1:
        max_reach = max(max_reach, jindex + nums[jindex])
        if max_reach >= n - 1:
            return True
        jindex += 1
        
    return max_reach >= n - 1

print(canJump([2, 3, 1, 1, 4]))  # True
print(canJump([3, 2, 1, 0, 4]))  # False
print(canJump([2, 5, 0, 0]))     # True
print(canJump([0]))              # True


                

