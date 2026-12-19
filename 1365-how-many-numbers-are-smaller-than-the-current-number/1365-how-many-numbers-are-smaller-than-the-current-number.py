class Solution(object):
    def smallerNumbersThanCurrent(self, nums):
        result=[]
        for i in range(0,len(nums)):
            count=0
            for j in range(0,len(nums)):
                if nums[i]>nums[j]:
                    count+=1
                
            result.append(count)    
        return result     
obj1=Solution()
print(obj1.smallerNumbersThanCurrent([7,7,7,7]))   