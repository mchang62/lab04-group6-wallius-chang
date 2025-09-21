Search Algorithm Comparison
by William Wallius and Michael Chang

How to Run
--------------------
To run the program:
  - python main.py
To run individual class tests: 
  - python random_number_list.py
  - python linear_search_list.py
  - python binary_search_list.py
To run top-level tester:
  - python search_experiment.py


Features
--------------------
- Parent-child inheritance structure for LinearSearchList and BinarySearchList with RandomNumberList as base class
- Linear search implementation with O(N) complexity tracking
- Binary search implementation with O(log N) complexity on sorted lists
- Search Experiment class that runs NUMBER_OF_RUNS=5 iterations with random keys
- Per-run comparison display showing found status, comparisons, and complexity
- Average comparison calculation with theoretical complexity validation
- Individual tests in each module with main guards in each file


Changelog
--------------------
[09-21]: Added per-class tests in each class with a top-level integrated tester in search_experiment.py
[09-21]: Added main() functions to each class file and main guards to each file
