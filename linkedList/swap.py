class Node:
    def __init__(self,data,next=None):
        self.data = data
        self.next = next

class Linkedlist:
    def __init__(self):
        self.head = None

    def insertAtEnd(self,value):
        temp = Node(value)
        if(self.head != None):
            t1 = self.head
            while(t1.next != None):
                t1 = t1.next
            t1.next = temp
        else:
            self.head = temp
        
    def swap(self):
        k = 3
        first = self.head
        count = 1
        while count < k:
            first = first.next
            count += 1
        temp = self.head
        length = 0
        while temp != None:
            length += 1
            temp = temp.next
        position = length - k + 1
        second = self.head
        count = 1
        while count < position:
            second = second.next
            count += 1
        first.data, second.data = second.data, first.data
        
    def printLL(self):
        t1 = self.head
        while(t1.next != None):
            print(t1.data)
            t1 = t1.next
        print(t1.data)

obj = Linkedlist()
obj.insertAtEnd(1)
obj.insertAtEnd(2)
obj.insertAtEnd(3)
obj.insertAtEnd(4)
obj.printLL()
obj.swap()
obj.printLL()