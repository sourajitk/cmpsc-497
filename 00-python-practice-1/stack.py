class _StackNode :
	def __init__( self, item, link ) :
		self.item = item
		self.next = link
		
class Stack :
    def __init__( self ):
        self._top = None
        self._size = 0
		
    def peek( self ):
        assert not self.is_empty(), "Cannot peek at an empty stack"
        return (self._top.item)
	
    def push( self, item ):
        ''' Method to push an item to the top of a Stack
        '''
        newNode = _StackNode(item, self._top)   # Creates new StackNode object with link 
        self._top = newNode                     # Update top node 
        self._size += 1                         # Increment size 
		
    def pop(self):
        ''' Method to pop an item from the top of a Stack
        '''
        if self._top is not None:
             popped = self._top.item        # Get popped item value 
             self._top = self._top.next     # Update links
             self._size -= 1                # Decrease size 
             return popped                  # Return popped item value 
		
    def __len__(self):
        ''' Overrides the Python len() method for Stack objects
        '''
        return self._size
		
    def is_empty(self):
        ''' Used to tell us whether the Stack is empty (returns a True or False)
        '''
        return self._top == None