class Solution(object):
    def finalValueAfterOperations(self, operations):
        x=0
        for i in operations:
            if i=="++X" or i=="X++":
                x+=1

            else:
                x-=1
        return x

S1=Solution()
print(S1.finalValueAfterOperations(["++X","++X","X++"]
))