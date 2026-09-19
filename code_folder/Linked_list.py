class Node : 
    def __init__(self,data):
        self.data = data 
        self.next = None
class LinkedList :
    def __init__(self):
        self.head =None
    #Insertion of data in Linked list
    def insert_begin (self,data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
        print(f"{data} Insert at beginning of the Linked List")

    def insert_end(self,data):
        new_node = Node(data)
        if self.head is None :
            self.head = new_node
            return 
        temp =self.head
        while temp.next is not None :
            temp = temp.next
        temp.next = new_node
        print(f"{data} Inserted at the end of the Linked List")

    def insert_at_position(self,data,pos):
        if  pos <1 :
            print("Invalid Position")
        if pos==1:
            self.insert_begin(data)
            return
        new_node = Node(data)
        temp = self.head
        for i in range(1,pos-1):
            if temp is None :
                print("Invalid Position")
                return
            temp = temp.next 
        if temp is None :
            print("Invalid position")
            return 
        new_node.next = temp.next
        temp.next = new_node
        print(f"{data} Inserted at  {pos} the positon")

    #Deletion of the data from linked list
    def delete_begin(self):
        if self.head is None :
            print("The Linked list is empty")
            return
        self.head = self.head.next
        print("The data is delete from the beginning")

    def delete_end(self):
        if self.head is None :
            print("Linked List is empty")
            return
        if self.head.next is None:
            self.head = None
            print("Deleted from end")
            return
        temp = self.head
        while temp.next.next is not None:
            temp = temp.next
        temp.next = None
        print("Deleted from end")

    def delete_at_position(self,pos):
        if self.head is None :
            print("Linked List is empty")
            return
        if pos < 0 :
            print("Invalid position to delete")
            return
        if pos == 1 :
            self.delete_begin()
            return
        temp = self.head 
        for i in range (1,pos-1):
            if temp.next is None:
                print("Invalid position")
                return
            temp = temp.next
        if temp.next is None:
            print("Invalid position")
            return
        temp.next = temp.next.next
        print(f"Data deleted form the {pos} position")

    #Making the copy of the Linked list 
    def copy_list(self):
        copied_list = LinkedList()
        temp = self.head
        while temp is not None:
            copied_list.insert_end(temp.data)
            temp = temp.next
        print("Linked List copied successfully")
        return copied_list 

    #Displaying Linked list 
    def display(self):
        if self.head is None :
            print("Linked List is Empty Nothing to display")
            return
        temp = self.head 
        print("Displaying the Linked List")
        while temp is not None : 
            print(temp.data, end = "->")
            temp = temp.next
        print("None")

#Starting of the Main program
ll = LinkedList()
while True:
    print("\n\tLINKED LIST MENU")
    print("1. Insert at Beginning")
    print("2. Insert at End")
    print("3. Insert at Specific Position")
    print("4. Delete at Beginning")
    print("5. Delete at End")
    print("6. Delete at Specific Position")
    print("7. Copy Linked List")
    print("8. Display Linked List")
    print("9. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        data = int(input("Enter data: "))
        ll.insert_begin(data)
    elif choice == 2:
        data = int(input("Enter data: "))
        ll.insert_end(data)
    elif choice == 3:
        data = int(input("Enter data: "))
        position = int(input("Enter position: "))
        ll.insert_at_position(data, position)
    elif choice == 4:
        ll.delete_begin()
    elif choice == 5:
        ll.delete_end()
    elif choice == 6:
        position = int(input("Enter position: "))
        ll.delete_at_position(position)
    elif choice == 7:
        copied = ll.copy_list()
        print("Copied Linked List:")
        copied.display()
    elif choice == 8:
        ll.display()
    elif choice == 9:
        print("Program exited")
        break
    else:
        print("Invalid choice")