"""
LinearSearchList - Child class implementing linear search
"""
from random_number_list import RandomNumberList

class LinearSearchList(RandomNumberList):
    """Child of RandomNumberList that implements linear search"""
    
    def linearSearch(self, key):
        """
        Search for a key in the list using linear search algorithm
        
        Args:
            key: The value to search for
            
        Returns:
            tuple: (found: boolean, comparisons: integer)
        """
        comparisons = 0
        
        for item in self.numbers:
            comparisons += 1
            if item == key:
                return (True, comparisons)
        
        return (False, comparisons)

def main():
    """Test function for LinearSearchList class"""
    print("Testing LinearSearchList class...")
    print("-" * 50)
    
    search_list = LinearSearchList(n=10, minValue=1, maxValue=20)
    print(f"Generated list: {search_list.numbers}")
    print()
    
    if search_list.numbers:
        existing_key = search_list.numbers[len(search_list.numbers)//2]
        print(f"Test 1: Searching for existing element: {existing_key}")
        found, comparisons = search_list.linearSearch(existing_key)
        print(f"Result: Found={found}, Comparisons={comparisons}")
        print()
    
    non_existing_key = 999
    print(f"Test 2: Searching for non-existing element: {non_existing_key}")
    found, comparisons = search_list.linearSearch(non_existing_key)
    print(f"Result: Found={found}, Comparisons={comparisons}")
    print(f"Expected comparisons for not found: {search_list.n}")
    print()
    
    if search_list.numbers:
        first_element = search_list.numbers[0]
        print(f"Test 3: Best case - searching for first element: {first_element}")
        found, comparisons = search_list.linearSearch(first_element)
        print(f"Result: Found={found}, Comparisons={comparisons}")
        print("Expected comparisons for best case: 1")
        print()
    
    if search_list.numbers:
        last_element = search_list.numbers[-1]
        print(f"Test 4: Worst case - searching for last element: {last_element}")
        found, comparisons = search_list.linearSearch(last_element)
        print(f"Result: Found={found}, Comparisons={comparisons}")
        print(f"Expected comparisons for worst case (if found): {search_list.n}")

if __name__ == "__main__":
    main()