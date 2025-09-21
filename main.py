"""
Main orchestrator for the search algorithm comparison project
This file creates the driver and calls SearchExperiment.run()
No business logic is implemented here.
"""

from search_experiment import SearchExperiment

def main():
    """
    Main function that creates the SearchExperiment driver and runs it.
    This is the entry point for the entire program.
    """
    # Create the search experiment driver
    driver = SearchExperiment()
    
    # Run the experiment with default parameters (n=20, minValue=1, maxValue=100)
    driver.run()

if __name__ == "__main__":
    main()