"""
BinarySearchList - Child class implementing binary search
"""
from random_number_list import RandomNumberList

class BinarySearchList(RandomNumberList):
    """Child of RandomNumberList that implements binary search on a sorted list"""
    
    def binarySearch(self, key):
        """
        Search for a key in a sorted list using binary search algorithm
        
        Args:
            key: The value to search for
            
        Returns:
            tuple: (found: boolean, comparisons: integer)
        """
        # Sort the list first
        numbers_list = sorted(self.numbers)
        comparisons = 0
        left = 0
        right = len(numbers_list) - 1
        
        while left <= right:
            comparisons += 1
            mid = (left + right) // 2
            
            if numbers_list[mid] == key:
                return (True, comparisons)
            elif numbers_list[mid] < key:
                left = mid + 1
            else:
                right = mid - 1
        
        return (False, comparisons)

def main():
    """Test function for BinarySearchList class"""
    print("Testing BinarySearchList class...")
    print("-" * 50)
    
    search_list = BinarySearchList(n=10, minValue=1, maxValue=20)
    original_list = search_list.numbers.copy()
    sorted_list = sorted(original_list)
    
    print(f"Original list: {original_list}")
    print(f"Sorted list: {sorted_list}")
    print()
    
    if sorted_list:
        existing_key = sorted_list[len(sorted_list)//2]
        print(f"Test 1: Searching for existing element: {existing_key}")
        found, comparisons = search_list.binarySearch(existing_key)
        print(f"Result: Found={found}, Comparisons={comparisons}")
        print(f"Expected max comparisons: ~{int(__import__('math').log2(search_list.n)) + 1}")
        print()
    
    non_existing_key = 999
    print(f"Test 2: Searching for non-existing element: {non_existing_key}")
    found, comparisons = search_list.binarySearch(non_existing_key)
    print(f"Result: Found={found}, Comparisons={comparisons}")
    print(f"Expected max comparisons: ~{int(__import__('math').log2(search_list.n)) + 1}")
    print()
    
    # Test with larger list to verify O(log n) behavior
    large_list = BinarySearchList(n=100, minValue=1, maxValue=200)
    print("Test 3: Testing with larger list (n=100)")
    
    total_comparisons = 0
    searches = 10
    for i in range(searches):
        key = (i + 1) * 20
        found, comparisons = large_list.binarySearch(key)
        total_comparisons += comparisons
    
    avg_comparisons = total_comparisons / searches
    print(f"Average comparisons over {searches} searches: {avg_comparisons:.2f}")
    print(f"Expected max comparisons (log2(100)): ~{int(__import__('math').log2(100)) + 1}")
    print()
    
    # Test best case (middle element after sorting)
    if sorted_list:
        middle_element = sorted_list[len(sorted_list)//2]
        print(f"Test 4: Best case potential - searching for middle element: {middle_element}")
        found, comparisons = search_list.binarySearch(middle_element)
        print(f"Result: Found={found}, Comparisons={comparisons}")

if __name__ == "__main__":
    main()