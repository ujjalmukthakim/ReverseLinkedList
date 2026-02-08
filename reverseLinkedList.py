class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

def reverse_linkedList(head):
    prev=None
    current=head
    while current:
        NodeNext=current.next
        current.next=prev
        prev=current
        current=NodeNext
    return prev



    
a=Node(10)
b=Node(20)
c=Node(30)
d=Node(40)

a.next=b
b.next=c
c.next=d

head=a
current=head

while current:
    print(current.data)
    current=current.next

head=reverse_linkedList(head)
print('It is reverse Linked List')
current=head

while current:
    print(current.data)
    current=current.next
