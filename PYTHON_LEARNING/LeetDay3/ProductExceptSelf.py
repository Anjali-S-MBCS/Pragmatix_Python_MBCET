nums=[1,2,3,4]    #product except self
pref=[1]*len(nums)
suff=[1]*len(nums)
pref[0]=1

for i in range(1, len(nums)):
    pref[i] = pref[i-1]*nums[i-1]
print(pref)

suff[len(nums)-1]=1
for i in range(len(nums)-2, -1, -1):
    suff[i] = suff[i+1]*nums[i+1]
print(suff)
