class Solution(object):
    def fizzBuzz(self, n):
        """
        :type n: int
        :rtype: List[str]
        """
        answer=[str(i) for i in range(1, n+1)]
        print(answer)
        for i in range(1, n+1):
            if i%3==0 and i%5==0:
                answer[i-1]= "FizzBuzz"
            elif i%3==0:
                answer[i-1]= "Fizz"
            elif i%5==0:
                answer[i-1]= "Buzz"
            else:
                continue
        return answer
        