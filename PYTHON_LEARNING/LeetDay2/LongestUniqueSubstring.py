
def lengthOfLongestSubstring(s):
    left=0
    maxlen=0
    hashset=set()
    for right in range(len(s)): #window size increasing
        while s[right] in hashset:
            hashset.remove(s[left])
            left+=1 #window size decreasing
        #add
        hashset.add(s[right])
        maxlen=max(maxlen, right-left+1)
    return maxlen

print(lengthOfLongestSubstring("abcabcbb"))

        

    