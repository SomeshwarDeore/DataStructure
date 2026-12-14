def Linear_Search(list,target)->int:
    for i in range(0,len(list)):
        if list[i]==target:
            return i
            break
    else:
        return -1
        return -1   
    
print(Linear_Search([1,2,3,4,5,6,7,8,9],int(input("Enter any number :"))))        