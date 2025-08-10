"""
Unit tests for the core module.
"""

import pytest
from src.dsa_project.core import (
    Node,
    LinkedList,
    Stack,
    Queue,
    fibonacci,
    binary_search,
    bubble_sort,
    quick_sort,
)


class TestNode:
    """Test cases for the Node class."""

    def test_node_creation(self):
        """Test creating a node with data."""
        node = Node(42)
        assert node.data == 42
        assert node.next is None

    def test_node_repr(self):
        """Test string representation of a node."""
        node = Node("test")
        assert repr(node) == "Node(test)"


class TestLinkedList:
    """Test cases for the LinkedList class."""

    def test_empty_linked_list(self):
        """Test creating an empty linked list."""
        ll = LinkedList()
        assert ll.head is None
        assert len(ll) == 0
        assert repr(ll) == "LinkedList([])"

    def test_append_to_empty_list(self):
        """Test appending to an empty list."""
        ll = LinkedList()
        ll.append(1)
        assert ll.head is not None
        assert ll.head.data == 1
        assert len(ll) == 1

    def test_append_multiple_items(self):
        """Test appending multiple items."""
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert len(ll) == 3
        assert ll.to_list() == [1, 2, 3]

    def test_prepend_to_empty_list(self):
        """Test prepending to an empty list."""
        ll = LinkedList()
        ll.prepend(1)
        assert ll.head.data == 1
        assert len(ll) == 1

    def test_prepend_multiple_items(self):
        """Test prepending multiple items."""
        ll = LinkedList()
        ll.prepend(1)
        ll.prepend(2)
        ll.prepend(3)
        assert len(ll) == 3
        assert ll.to_list() == [3, 2, 1]

    def test_search_existing_item(self):
        """Test searching for an existing item."""
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        result = ll.search(2)
        assert result is not None
        assert result.data == 2

    def test_search_nonexistent_item(self):
        """Test searching for a non-existent item."""
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        result = ll.search(5)
        assert result is None

    def test_delete_first_item(self):
        """Test deleting the first item."""
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        assert ll.delete(1) is True
        assert len(ll) == 1
        assert ll.to_list() == [2]

    def test_delete_middle_item(self):
        """Test deleting an item from the middle."""
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.delete(2) is True
        assert len(ll) == 2
        assert ll.to_list() == [1, 3]

    def test_delete_nonexistent_item(self):
        """Test deleting a non-existent item."""
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        assert ll.delete(5) is False
        assert len(ll) == 2


class TestStack:
    """Test cases for the Stack class."""

    def test_empty_stack(self):
        """Test creating an empty stack."""
        stack = Stack()
        assert stack.is_empty() is True
        assert stack.size() == 0
        assert stack.pop() is None
        assert stack.peek() is None

    def test_push_and_pop(self):
        """Test pushing and popping items."""
        stack = Stack()
        stack.push(1)
        stack.push(2)
        stack.push(3)
        assert stack.size() == 3
        assert stack.pop() == 3
        assert stack.pop() == 2
        assert stack.pop() == 1
        assert stack.pop() is None

    def test_peek(self):
        """Test peeking at the top item."""
        stack = Stack()
        stack.push(1)
        stack.push(2)
        assert stack.peek() == 2
        assert stack.size() == 2  # Size should not change

    def test_stack_repr(self):
        """Test string representation of stack."""
        stack = Stack()
        stack.push(1)
        stack.push(2)
        assert repr(stack) == "Stack([1, 2])"


class TestQueue:
    """Test cases for the Queue class."""

    def test_empty_queue(self):
        """Test creating an empty queue."""
        queue = Queue()
        assert queue.is_empty() is True
        assert queue.size() == 0
        assert queue.dequeue() is None
        assert queue.front() is None

    def test_enqueue_and_dequeue(self):
        """Test enqueuing and dequeuing items."""
        queue = Queue()
        queue.enqueue(1)
        queue.enqueue(2)
        queue.enqueue(3)
        assert queue.size() == 3
        assert queue.dequeue() == 1
        assert queue.dequeue() == 2
        assert queue.dequeue() == 3
        assert queue.dequeue() is None

    def test_front(self):
        """Test getting the front item."""
        queue = Queue()
        queue.enqueue(1)
        queue.enqueue(2)
        assert queue.front() == 1
        assert queue.size() == 2  # Size should not change

    def test_queue_repr(self):
        """Test string representation of queue."""
        queue = Queue()
        queue.enqueue(1)
        queue.enqueue(2)
        assert repr(queue) == "Queue([1, 2])"


class TestAlgorithms:
    """Test cases for algorithm functions."""

    def test_fibonacci(self):
        """Test Fibonacci function."""
        assert fibonacci(0) == 0
        assert fibonacci(1) == 1
        assert fibonacci(2) == 1
        assert fibonacci(3) == 2
        assert fibonacci(4) == 3
        assert fibonacci(5) == 5
        assert fibonacci(10) == 55

    def test_binary_search_found(self):
        """Test binary search when item is found."""
        arr = [1, 3, 5, 7, 9, 11, 13, 15]
        assert binary_search(arr, 1) == 0
        assert binary_search(arr, 7) == 3
        assert binary_search(arr, 15) == 7

    def test_binary_search_not_found(self):
        """Test binary search when item is not found."""
        arr = [1, 3, 5, 7, 9, 11, 13, 15]
        assert binary_search(arr, 0) is None
        assert binary_search(arr, 10) is None
        assert binary_search(arr, 20) is None

    def test_binary_search_empty_array(self):
        """Test binary search on empty array."""
        assert binary_search([], 5) is None

    def test_bubble_sort(self):
        """Test bubble sort algorithm."""
        arr = [64, 34, 25, 12, 22, 11, 90]
        sorted_arr = bubble_sort(arr)
        assert sorted_arr == [11, 12, 22, 25, 34, 64, 90]
        # Original array should not be modified
        assert arr == [64, 34, 25, 12, 22, 11, 90]

    def test_bubble_sort_empty_array(self):
        """Test bubble sort on empty array."""
        assert bubble_sort([]) == []

    def test_bubble_sort_single_element(self):
        """Test bubble sort on single element array."""
        assert bubble_sort([42]) == [42]

    def test_quick_sort(self):
        """Test quick sort algorithm."""
        arr = [64, 34, 25, 12, 22, 11, 90]
        sorted_arr = quick_sort(arr)
        assert sorted_arr == [11, 12, 22, 25, 34, 64, 90]

    def test_quick_sort_empty_array(self):
        """Test quick sort on empty array."""
        assert quick_sort([]) == []

    def test_quick_sort_single_element(self):
        """Test quick sort on single element array."""
        assert quick_sort([42]) == [42]

    def test_quick_sort_duplicates(self):
        """Test quick sort with duplicate elements."""
        arr = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]
        sorted_arr = quick_sort(arr)
        assert sorted_arr == [1, 1, 2, 3, 3, 4, 5, 5, 5, 6, 9]


if __name__ == "__main__":
    pytest.main([__file__]) 