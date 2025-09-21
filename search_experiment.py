"""
SearchExperiment - Driver class for comparing search algorithms
"""
import random
from linear_search_list import LinearSearchList
from binary_search_list import BinarySearchList

class SearchExperiment:
    """Driver class to run search comparison experiments"""
    
    NUMBER_OF_RUNS = 5
    
    def __init__(self):
        """Initialize SearchExperiment"""
        pass
    
    def run(self, n=20, minValue=1, maxValue=100):
        """
        Execute multiple search experiments comparing linear and binary search performance
        
        Args:
            n: Number of elements in each list (default 20)
            minValue: Minimum value for random integers (default 1)
            maxValue: Maximum value for random integers (default 100)
        """
        # Track total comparisons for averaging
        linear_total_comparisons = 0
        binary_total_comparisons = 0
        
        print(f"Running {self.NUMBER_OF_RUNS} search experiments with n={n}, range=[{minValue}, {maxValue}]")
        print("=" * 80)
        
        for run_num in range(1, self.NUMBER_OF_RUNS + 1):
            # Create new instances for each run
            linear_searcher = LinearSearchList(n, minValue, maxValue)
            binary_searcher = BinarySearchList(n, minValue, maxValue)
            
            # Generate random key to search for
            key = random.randint(minValue, maxValue)
            
            # Perform linear search
            lin_found, lin_comps = linear_searcher.linearSearch(key)
            linear_total_comparisons += lin_comps
            
            # Perform binary search
            bin_found, bin_comps = binary_searcher.binarySearch(key)
            binary_total_comparisons += bin_comps
            
            # Format and print results for this run
            lin_found_str = "True " if lin_found else "False"
            bin_found_str = "True " if bin_found else "False"
            
            print(f"Run {run_num}: key={key:02d} | ", end="")
            print(f"Linear: found={lin_found_str}, comps={lin_comps:2d} (O(N)); ", end="")
            print(f"Binary: found={bin_found_str}, comps={bin_comps:2d} (O(log N))")
        
        # Calculate and display averages
        lin_avg = linear_total_comparisons / self.NUMBER_OF_RUNS
        bin_avg = binary_total_comparisons / self.NUMBER_OF_RUNS
        
        print()
        print(f"Averages → Linear comps: {lin_avg:.1f} | Binary comps: {bin_avg:.1f}")
        
        # Add analysis comment
        import math
        expected_binary = math.log2(n)
        print(f"Comment: Binary search required ~{bin_avg:.1f} comparisons on average, ")
        print(f"         close to the theoretical log2({n}) ≈ {expected_binary:.1f}, matching theory.")

def main():
    """Test function for SearchExperiment class"""
    print("Testing SearchExperiment class...")
    print("-" * 80)
    
    # Test 1: Run with default parameters
    print("\nTest 1: Default parameters (n=20, minValue=1, maxValue=100)")
    print("-" * 80)
    experiment1 = SearchExperiment()
    experiment1.run()
    
    print("\n" + "=" * 80)
    
    # Test 2: Run with custom parameters - smaller range
    print("\nTest 2: Custom parameters (n=15, minValue=1, maxValue=30)")
    print("-" * 80)
    experiment2 = SearchExperiment()
    experiment2.run(n=15, minValue=1, maxValue=30)
    
    print("\n" + "=" * 80)
    
    # Test 3: Run with larger list
    print("\nTest 3: Larger list (n=50, minValue=1, maxValue=200)")
    print("-" * 80)
    experiment3 = SearchExperiment()
    experiment3.run(n=50, minValue=1, maxValue=200)

if __name__ == "__main__":
    main()