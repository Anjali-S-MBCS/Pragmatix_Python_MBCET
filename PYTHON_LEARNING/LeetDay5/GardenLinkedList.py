class Node:
    def __init__(self, data):
        self.data = data 
        self.next = None  

def insert(head, data):
    newNode = Node(data)
    if head is None:
        return newNode
    else:
        temp = head
        while temp.next != None:
            temp = temp.next
        temp.next = newNode
    return head

def reverse(head):
    if head is None or head.next is None:
        return head

    p = head
    q = p.next
    head.next = None

    while q is not None:
        nextNode = q.next 
        q.next = p        
        p = q          
        q = nextNode   

    head = p             
    return head


def swap(head, a, b):
    if a == b:
        return head

  
    nodeA = head
    while nodeA is not None and nodeA.data != a:
        nodeA = nodeA.next

  
    nodeB = head
    while nodeB is not None and nodeB.data != b:
        nodeB = nodeB.next


    if nodeA is not None and nodeB is not None:
        nodeA.data, nodeB.data = nodeB.data, nodeA.data

    return head

def disp(head):
    temp = head
    while temp != None:
        print(temp.data, end=" ")
        temp = temp.next

# --- Main ---
n = int(input())
plant_ids = list(map(int, input().split()))
a, b = map(int, input().split())
head = None
for plant_id in plant_ids:
    head = insert(head, plant_id) 

head = reverse(head)
head = swap(head, a, b)
disp(head)
