
def Binary_Search(Array:list,target:int,start:int,end:int)->int:
    
    if start>end:
        return -1
    
    mid=(start+end)//2
    
    if Array[mid]==target:
        return mid
    
    else:
        
        if Array[mid]>target:     
            end=mid-1
            return Binary_Search(Array,target,start,end)
            
        elif Array[mid]<target:
            start=mid+1
            return Binary_Search(Array,target,start,end)   

Array=[8,12,13,15,17,20,34,45]        
start=0 
end=len(Array)-1   
target=int(input("Enter any number :"))                     
print("Element found at index :",Binary_Search(Array,target,start,end))          