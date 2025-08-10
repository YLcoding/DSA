class QuickSortSolution:
    @staticmethod
    def solve(input_data: str) -> str:
        """
        Implement Quick Sort algorithm.
        
        Input format: space-separated integers
        Output format: space-separated sorted integers
        """
        # Parse input
        numbers = list(map(int, input_data.strip().split()))
        
        # Quick sort implementation
        def quick_sort(arr):
            if len(arr) <= 1:
                return arr
            
            pivot = arr[len(arr) // 2]
            left = [x for x in arr if x < pivot]
            middle = [x for x in arr if x == pivot]
            right = [x for x in arr if x > pivot]
            
            return quick_sort(left) + middle + quick_sort(right)
        
        # Sort the array
        sorted_numbers = quick_sort(numbers)
        
        # Return as space-separated string
        return ' '.join(map(str, sorted_numbers)) 