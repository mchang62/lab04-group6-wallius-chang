"""
RandomNumberList - Parent class for generating random number lists
"""
import random

class RandomNumberList:
    """Parent class that builds and stores a list of n random integers"""
    
    def __init__(self, n=20, minValue=1, maxValue=100):
        """
        Initialize a RandomNumberList instance with a list of random integers
        
        Args:
            n: Number of random integers to generate (default 20)
            minValue: Minimum value for random integers (default 1)
            maxValue: Maximum value for random integers (default 100)
        """
        self.n = n
        self.minValue = minValue
        self.maxValue = maxValue
        self.numbers = self.generateNumbers()
    
    def generateNumbers(self):
        """
        Produce a list of n random integers in the inclusive range [minValue, maxValue]
        
        Returns:
            list: List of n random integers
        """
        numbers_list = []
        for _ in range(self.n):
            random_value = random.randint(self.minValue, self.maxValue)
            numbers_list.append(random_value)
        return numbers_list

def main():
    """Test function for RandomNumberList class"""
    print("Testing RandomNumberList class...")
    print("-" * 50)
    
    print("Test 1: Default parameters (n=20, minValue=1, maxValue=100)")
    list1 = RandomNumberList()
    print(f"Generated {list1.n} numbers:")
    print(list1.numbers)
    print()
    
    print("Test 2: Custom parameters (n=10, minValue=10, maxValue=50)")
    list2 = RandomNumberList(n=10, minValue=10, maxValue=50)
    print(f"Generated {list2.n} numbers:")
    print(list2.numbers)
    print()
    
    print("Test 3: Verifying range constraints")
    list3 = RandomNumberList(n=100, minValue=1, maxValue=10)
    numbers = list3.numbers
    min_val = min(numbers)
    max_val = max(numbers)
    print(f"Generated {len(numbers)} numbers between {list3.minValue} and {list3.maxValue}")
    print(f"Actual min: {min_val}, Actual max: {max_val}")
    print(f"Range check passed: {min_val >= list3.minValue and max_val <= list3.maxValue}")

if __name__ == "__main__":
    main()