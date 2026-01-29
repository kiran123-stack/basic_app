class Node:
    def __init__(self, data):
       
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
            new=Node(data)

            if self.head is None:
                self.head = new
                new.next = new
                return
            
            temp=self.head

            while temp.next!= self.head:
                temp = temp.next
                
            temp.next = new 
            new.next = self.head
            

           

    def display(self):
          if self.head is None:
              return
          

          temp = self.head

          while True:
            print(temp.data, end=" -> ")
            temp = temp.next
            if temp == self.head:
                break
          print("move back to head")


            
q=LinkedList()
q.append(10)
q.append(20)
q.append(30)
q.display()               