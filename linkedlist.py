class node :
    def __init__(self,data):
        self.data = data
        self.next = None
a = node("a")
b = node("b")
c = node("c")
d = node("d")
head = a
a.next = b
b.next =c
c.next = d
curr = head
while (curr is not  None):
    print(curr.data)
    curr = curr.next
        