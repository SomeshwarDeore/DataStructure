class Solution(object):
    def buildArray(self, nums):
        result=[]
        for i in nums:
            result.append(nums[i])
        return result   

obj1=Solution()
print(obj1.buildArray([0,3,2,1,5,4]))     