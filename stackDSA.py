stack=[]
max_size=5

while True:
    print("1.Insert")
    print("2.Delete")
    print("3.Display")
    print("4.exit")
    ch=int(input("Enter your choice:"))
    
    if ch==1:
        if len(stack)<max_size:
            value=int(input("insert element:"))
            stack.append(value)
            
        else:
            print("stack is overflow")
            
    elif ch==2:
        if len(stack)>0:
            value=int(input("delete element:"))
            stack.pop(value)
            print(stack)
            
        else:
            print("stack is underflow")  
            
    elif ch==3:
        print(stack[::-1])  
        
    elif ch==4:
        print("Program is end")
        
    else:
        print("invalid choice")                