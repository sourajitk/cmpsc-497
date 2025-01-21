class _StackNode:
    def __init__(self, item, link):
        self.item = item
        self.next = link


class Stack:
    def __init__(self):
        self._top = None
        self._size = 0

    def peek(self):
        """Return the item at the top of the stack without removing it."""
        assert not self.is_empty(), "Cannot peek at an empty stack"
        return self._top.item

    def push(self, item):
        """Push an item to the top of the stack."""
        if self._top is None:
            obj = _StackNode(item, None)
            self._top = obj
        else:
            obj = _StackNode(item, self._top)
            self._top = obj
        self._size += 1

    def pop(self):
        """Remove and return the item at the top of the stack."""
        if not self.is_empty():
            item=self._top.item
            self._top = self._top.next
            self._size -= 1
            return item

    def __len__(self):
        """Return the number of items in the stack."""
        return self._size

    def is_empty(self):
        """Return True if the stack is empty; otherwise, False."""
        if self._size == 0:
            return True
        else:
            return False
