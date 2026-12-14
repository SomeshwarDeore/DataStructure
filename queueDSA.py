queue = []
max_size = 5

while True:
    print("\n1. Insert")
    print("2. Delete")
    print("3. Display")
    print("4. Exit")

    ch = int(input("Enter your choice: "))

    if ch == 1:
        if len(queue) < max_size:
            value = int(input("Insert element: "))
            queue.append(value)

        else:
            print("Queue is Overflow")

    elif ch == 2:
        if len(queue) > 0:
            value = queue.pop(0)
            print("Deleted element:", value)

        else:
            print("Queue is Underflow")

    elif ch == 3:
        print("Queue:", queue)

    elif ch == 4:
        print("Program is ended")
        break

    else:
        print("Invalid choice")