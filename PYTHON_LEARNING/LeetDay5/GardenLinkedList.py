class Node:
    def __init__(self, data):
        self.data = data 
        self.next = None  

def insert(head, data):
    newNode=Node(data)
    if head is None:
        return newNode
    else:
        temp=head
        while temp.next!=None:
            temp=temp.next
        temp.next=newNode
    return head

def reverse(head):
    if head is None or head.next is None:
        return head

    p = head
    q = p.next
    head.next = None

    while q is not None:
        nextNode = q.next  # Save the rest of the list
        q.next = p         # Reverse the pointer to point backward
        p = q              # Move p forward
        q = nextNode       # Move q forward

    head = p               # p is now at the old tail (the new head)
    return head

def disp(head):
    temp=head
    while temp!=None:
        print(temp.data)
        temp=temp.next

l=[106, 105, 104, 103, 102, 101]
for i in l:
    x=insert(None, i)
y=reverse(x)
disp(y)
        