class Solution(object):
    def search(self,Array, target):
        start=0
        end=len(Array)-1
        
        while start<=end:
            mid=(start+end)//2
            
            if Array[mid]==target:
                return mid
            
            elif Array[mid]>target:
                start=0
                end=mid-1
            else:
                start=mid+1 
        return -1           
obj1=Solution()
result=obj1.search([1,2,3,4,5],3)    
print(result)