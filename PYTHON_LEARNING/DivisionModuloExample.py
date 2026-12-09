n=int(input("Enter change amount: "))   # n = 242

c100 = n // 100      # c100=2
n = n % 100          # n = 42

c50 = n // 50        # c50=0
n = n % 50           # will not change if not divisible! n=42

c20 = n // 20
n = n % 20

c10 = n // 10
n = n % 10

c5 = n // 5
n = n % 5

c2 = n // 2
n = n % 2

c1 = n 

total = c100 + c50 + c20 + c10 + c5 + c2 + c1
print("Mininmum number of notes needed: ", total)
print("Split: ")
print("100:%d\n50:%d\n20:%d\n10:%d\n5:%d\n2:%d\n1:%d" % (c100, c50, c20, c10, c5, c2, c1))

