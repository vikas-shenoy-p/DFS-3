class Solution:
    def confusingNumberII(self, n: int) -> int:
        #Method 1 - Brute force - 1 to n, check if they are confusing
        #Method 2 - DFS - build numbers using only rotatable digits (0,1,6,8,9), count the ones whose rotation differs
        #TC O(5^d * d) - d = number of digits in n: 5 choices per digit, rotating each costs O(d)
        #SC O(d) recursion depth
        rotate={0:0,1:1,6:9,8:8,9:6}
        count=0

        def isConfusing(num): #rotate num 180 and see if it's different
            original=num
            rotated=0
            while num>0:
                d=num%10 #take the last digit
                rotated=rotated*10+rotate[d] #it becomes the first digit of the rotated number (reversal + flip)
                num//=10
            return rotated!=original

        def dfs(num):
            nonlocal count
            #logic
            if num!=0 and isConfusing(num):
                count+=1
            for d in [0,1,6,8,9]: #try appending each valid digit
                newnum=num*10+d
                if newnum==0: #don't build numbers with leading zeros (0 -> 00 -> 000...)
                    continue
                if newnum>n: #too big -> stop (bigger digits are even bigger, so break)
                    break
                dfs(newnum)

        dfs(0)
        return count
