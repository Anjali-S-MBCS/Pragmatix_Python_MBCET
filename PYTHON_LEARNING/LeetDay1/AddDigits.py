class Solution(object):
    def addDigits(self, num):
        """
        :type num: int
        :rtype: int
        """
        if num<10:
            return num
        temp=num
        tot=0
        while temp>0:
            tot+= temp%10
            temp= temp//10
        f=1
        while f==1:
            if tot<9:
                f=0
                return tot
                break
            else:
                tot2=tot
                while tot2>0:
                    tot= tot2%10
                    tot2+= tot2%10
       

