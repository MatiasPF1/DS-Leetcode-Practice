def reversedLinkedList(self,head):
    current=head
    previous=None
    while current != None :
        temporary=current.next

        current.next=previous
        previous=current
        current =temporary
    return previous

'''
Example Of Algorithm 

List = 1 --> 2 --> 3 --> 4--> 5

First Step:

current = 1
previous = None 

temporary = current.next = 2
current.next=previus           therefore: 1 --> None 
previous=current               therefore: None --> 1 --> None 
current = temporary            therefore 2 --> 1 --> None 

'''

