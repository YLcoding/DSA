"""
Core module containing basic data structures and utility functions.
"""

from typing import Any, List, Optional, TypeVar, Generic
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

T = TypeVar("T")


class Node(Generic[T]):
    """A simple node class for linked data structures."""

    def __init__(self, data: T) -> None:
        self.data = data
        self.next: Optional["Node[T]"] = None

    def __repr__(self) -> str:
        return f"Node({self.data})"


class LinkedList(Generic[T]):
    """A simple singly linked list implementation."""

    def __init__(self) -> None:
        self.head: Optional[Node[T]] = None
        self.size = 0

    def append(self, data: T) -> None:
        """Add a new node at the end of the list."""
        new_node = Node(data)
        
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node
        
        self.size += 1

    def prepend(self, data: T) -> None:
        """Add a new node at the beginning of the list."""
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
        self.size += 1

    def delete(self, data: T) -> bool:
        """Delete the first occurrence of a node with the given data."""
        if self.head is None:
            return False

        if self.head.data == data:
            self.head = self.head.next
            self.size -= 1
            return True

        current = self.head
        while current.next is not None:
            if current.next.data == data:
                current.next = current.next.next
                self.size -= 1
                return True
            current = current.next

        return False

    def search(self, data: T) -> Optional[Node[T]]:
        """Search for a node with the given data."""
        current = self.head
        while current is not None:
            if current.data == data:
                return current
            current = current.next
        return None

    def to_list(self) -> List[T]:
        """Convert the linked list to a Python list."""
        result = []
        current = self.head
        while current is not None:
            result.append(current.data)
            current = current.next
        return result

    def __len__(self) -> int:
        return self.size

    def __repr__(self) -> str:
        return f"LinkedList({self.to_list()})"


class Stack(Generic[T]):
    """A simple stack implementation using a list."""

    def __init__(self) -> None:
        self.items: List[T] = []

    def push(self, item: T) -> None:
        """Add an item to the top of the stack."""
        self.items.append(item)

    def pop(self) -> Optional[T]:
        """Remove and return the top item from the stack."""
        if self.is_empty():
            return None
        return self.items.pop()

    def peek(self) -> Optional[T]:
        """Return the top item without removing it."""
        if self.is_empty():
            return None
        return self.items[-1]

    def is_empty(self) -> bool:
        """Check if the stack is empty."""
        return len(self.items) == 0

    def size(self) -> int:
        """Return the number of items in the stack."""
        return len(self.items)

    def __repr__(self) -> str:
        return f"Stack({self.items})"


class Queue(Generic[T]):
    """A simple queue implementation using a list."""

    def __init__(self) -> None:
        self.items: List[T] = []

    def enqueue(self, item: T) -> None:
        """Add an item to the end of the queue."""
        self.items.append(item)

    def dequeue(self) -> Optional[T]:
        """Remove and return the first item from the queue."""
        if self.is_empty():
            return None
        return self.items.pop(0)

    def front(self) -> Optional[T]:
        """Return the first item without removing it."""
        if self.is_empty():
            return None
        return self.items[0]

    def is_empty(self) -> bool:
        """Check if the queue is empty."""
        return len(self.items) == 0

    def size(self) -> int:
        """Return the number of items in the queue."""
        return len(self.items)

    def __repr__(self) -> str:
        return f"Queue({self.items})"


def fibonacci(n: int) -> int:
    """Calculate the nth Fibonacci number using dynamic programming."""
    if n <= 0:
        return 0
    if n == 1:
        return 1

    # Use dynamic programming to avoid redundant calculations
    fib = [0] * (n + 1)
    fib[1] = 1

    for i in range(2, n + 1):
        fib[i] = fib[i - 1] + fib[i - 2]

    return fib[n]


def binary_search(arr: List[T], target: T) -> Optional[int]:
    """Perform binary search on a sorted array."""
    left, right = 0, len(arr) - 1

    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return None


def bubble_sort(arr: List[T]) -> List[T]:
    """Sort a list using bubble sort algorithm."""
    n = len(arr)
    arr_copy = arr.copy()

    for i in range(n):
        for j in range(0, n - i - 1):
            if arr_copy[j] > arr_copy[j + 1]:
                arr_copy[j], arr_copy[j + 1] = arr_copy[j + 1], arr_copy[j]

    return arr_copy


def quick_sort(arr: List[T]) -> List[T]:
    """Sort a list using quick sort algorithm."""
    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    return quick_sort(left) + middle + quick_sort(right)


# Example usage and testing
if __name__ == "__main__":
    # Test LinkedList
    print("Testing LinkedList:")
    ll = LinkedList[int]()
    ll.append(1)
    ll.append(2)
    ll.append(3)
    print(f"LinkedList: {ll}")
    print(f"Size: {len(ll)}")
    print(f"Search for 2: {ll.search(2)}")
    print(f"Search for 5: {ll.search(5)}")

    # Test Stack
    print("\nTesting Stack:")
    stack = Stack[int]()
    stack.push(1)
    stack.push(2)
    stack.push(3)
    print(f"Stack: {stack}")
    print(f"Pop: {stack.pop()}")
    print(f"Peek: {stack.peek()}")
    print(f"Size: {stack.size()}")

    # Test Queue
    print("\nTesting Queue:")
    queue = Queue[int]()
    queue.enqueue(1)
    queue.enqueue(2)
    queue.enqueue(3)
    print(f"Queue: {queue}")
    print(f"Dequeue: {queue.dequeue()}")
    print(f"Front: {queue.front()}")
    print(f"Size: {queue.size()}")

    # Test algorithms
    print("\nTesting Algorithms:")
    print(f"Fibonacci(10): {fibonacci(10)}")
    
    arr = [1, 3, 5, 7, 9, 11, 13, 15]
    print(f"Binary search for 7 in {arr}: {binary_search(arr, 7)}")
    print(f"Binary search for 10 in {arr}: {binary_search(arr, 10)}")
    
    unsorted = [64, 34, 25, 12, 22, 11, 90]
    print(f"Bubble sort of {unsorted}: {bubble_sort(unsorted)}")
    print(f"Quick sort of {unsorted}: {quick_sort(unsorted)}") 