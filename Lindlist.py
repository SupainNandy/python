class Node:
    def __init__(self,data):
        self.data=data
        self.next=None


class LinkedList:
    def __init__(self):
        self.head=None

    #Inserting element into the beginning
    def insert_beginning(self,data):
        new_node = Node(data)

        new_node.next=self.head
        self.head=new_node

    #Inserting into end
    def insert_end(self,data):
        new_node = Node(data=data)

        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node


    #Display
    def display(self):
        current = self.head

        while current is not None:
            print(current.data, end="->")
            current = current.next

        print ("None")

    #Search a value
    def search(self,target):
        cur= self.head
        position=0

        while cur is not None:
            if cur.data == target:
                return position
            cur = cur.next
            position += 1

        return -1

    #Calculate length
    def get_length