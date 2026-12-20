class Solution:
    def getConcatenation(self, nums):
        result = [0] * len(nums) * 2

        for i in range(len(nums)):
            result[i] = nums[i]
            result[len(nums) + i] = nums[i]

        return result
obj=Solution()
print(obj.getConcatenation([1,2,3,4,5]))
     