class Solution(object):
    def containsDuplicate(self,nums):
        freq={}
        for i in nums:
            if i in freq:
                freq[i]+=1
            else:
                freq[i]=1      
        
        for value in freq.values():
            if value>=2:
               return True
               break
        else:
            return False
                   
S1=Solution()
print(S1.containsDuplicate([1,2,3,4,1000,21,643,9,1]))