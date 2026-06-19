COMMANDS = {
    "Input Utilities": {
        "input_matrix": "Read a matrix interactively. Optionally specify rows/cols/dtype/sep.",
        "input_list": "Read a 1D list. Optionally specify n/dtype/sep.",
        "input_linked_list": "Read values from stdin, return a ListNode head.",
        "input_tree": "Read level-order values (null for gaps), return TreeNode root.",
        "input_grid": "Read lines until blank line, return list of strings.",
    },
    "String Algorithms": {
        "is_anagram": "Check if two strings are anagrams (same chars, same count).",
        "is_palindrome": "Check if a string reads the same forwards and backwards.",
        "is_balanced": "Check if brackets/parens/braces in string are balanced.",
        "reverse_words": "Reverse the order of space-separated words in a string.",
        "longest_common_prefix": "Find the longest common prefix among a list of strings.",
        "longest_substring": "Length of longest substring without repeating characters.",
        "count_vowels": "Count vowels (a/e/i/o/u) in a string.",
        "is_subsequence": "Check if s is a subsequence of t (order-preserving).",
        "compress_string": "Run-length encode a string (aabbb -> a2b3).",
        "decompress_string": "Decode a run-length encoded string (a2b3 -> aabbb).",
        "is_rotation": "Check if s2 is a rotation of s1.",
        "str_str": "Find first index of needle in haystack (-1 if none).",
        "is_pangram": "Check if a string contains every letter a-z.",
        "rabin_karp": "Rabin-Karp string matching. Returns list of start indices.",
        "kmp_search": "KMP string matching. Returns list of start indices.",
    },
    "Math & Number Theory": {
        "is_prime": "Check if n is a prime number.",
        "sieve": "Return list of all primes up to n using Sieve of Eratosthenes.",
        "prime_factors": "Return list of prime factors of n.",
        "gcd": "Greatest common divisor of a and b.",
        "lcm": "Least common multiple of a and b.",
        "is_perfect_square": "Check if n is a perfect square.",
        "is_power_of_two": "Check if n is a power of two.",
        "is_power_of_three": "Check if n is a power of three.",
        "nCr": "Binomial coefficient: n choose r.",
        "nPr": "Permutation: n permute r (n! / (n-r)!).",
        "fibonacci": "Return a list of the first n Fibonacci numbers.",
        "is_armstrong": "Check if n is an Armstrong (narcissistic) number.",
        "collatz_sequence": "Return Collatz sequence for n (conjecture path).",
        "is_perfect_number": "Check if n equals sum of its proper divisors.",
        "hamming_weight": "Count the number of 1 bits in binary representation of n.",
        "matrix_multiply": "Multiply two 2D matrices (m x k * k x n).",
    },
    "Array Algorithms": {
        "rotate": "Rotate list arr by k positions to the right (in-place).",
        "chunk": "Split arr into subarrays of a given size.",
        "flatten": "Flatten a nested list one level deep.",
        "two_sum": "Return indices of two numbers that add up to target.",
        "max_subarray_sum": "Maximum subarray sum using Kadane's algorithm.",
        "kadane": "Kadane's algorithm — max subarray sum (alias for max_subarray_sum).",
        "kadane_2d": "Maximum sum rectangle in a 2D matrix.",
        "merge_intervals": "Merge overlapping intervals [[s1,e1], [s2,e2], ...].",
        "binary_search": "Return index of target in sorted arr, or -1 if not found.",
        "first_occurrence": "Find first occurrence index of target in sorted array.",
        "last_occurrence": "Find last occurrence index of target in sorted array.",
        "find_peak": "Find a peak element (any local peak) in an array.",
        "find_duplicate": "Find the duplicate number in an array (Floyd's algorithm).",
        "product_except_self": "Product of array except the current element at each index.",
        "missing_number": "Find the missing number in an array from 0..n.",
        "next_permutation": "Rearrange arr into the next lexicographic permutation.",
        "merge_sorted": "Merge two sorted lists into a single sorted list.",
        "majority_element": "Find the majority element (> n/2 occurrences) using Boyer-Moore.",
    },
    "Sorting": {
        "bubble_sort": "Return a sorted copy of arr using bubble sort.",
        "selection_sort": "Return a sorted copy of arr using selection sort.",
        "insertion_sort": "Return a sorted copy of arr using insertion sort.",
        "merge_sort": "Return a sorted copy of arr using merge sort (stable O(n log n)).",
        "quick_sort": "Return a sorted copy of arr using quicksort (Lomuto partition).",
        "heap_sort": "Return a sorted copy of arr using heap sort.",
    },
    "Linked Lists": {
        "ListNode": "Linked list node. Use ListNode.from_list(values) to construct.",
        "print_linked_list": "Print a linked list as space-separated values.",
        "linked_list_to_list": "Convert a linked list head to a Python list.",
        "reverse_linked_list": "Reverse a linked list in-place, return new head.",
        "detect_cycle": "Detect cycle in a linked list using Floyd's algorithm.",
        "middle_node": "Return the middle node of a linked list.",
    },
    "Trees": {
        "TreeNode": "Binary tree node. Use TreeNode.from_level_order(values) to construct.",
        "print_tree": "Print a binary tree sideways in ASCII.",
        "has_path_sum": "Check if root-to-leaf path sums to target.",
    },
    "Dynamic Programming": {
        "climbing_stairs": "Number of ways to climb n steps (1 or 2 at a time).",
        "coin_change": "Fewest coins needed to make amount (-1 if impossible).",
        "longest_common_subsequence": "Return the longest common subsequence string of s1 and s2.",
        "longest_increasing_subsequence": "Length of the longest increasing subsequence.",
        "edit_distance": "Levenshtein distance (minimum edits) between two strings.",
        "knapsack_01": "Maximum value for 0/1 knapsack given weights, values, capacity.",
        "longest_palindromic_substring": "Return the longest palindromic substring.",
        "word_break": "Check if s can be segmented into dictionary words.",
        "unique_paths": "Number of unique paths in an m x n grid (down/right moves).",
        "minimum_path_sum": "Minimum sum path from top-left to bottom-right in a grid.",
    },
    "Greedy Algorithms": {
        "activity_selection": "Select maximum number of non-overlapping activities.",
        "fractional_knapsack": "Maximum value of items that fit in a knapsack (fractional allowed).",
        "minimum_coins": "Minimum coins for amount (greedy, canonical systems only).",
        "job_sequencing": "Job sequencing with deadlines to maximize profit.",
        "minimum_platforms": "Minimum platforms needed for given train schedules.",
        "huffman_encoding": "Build Huffman codes and return encoded string.",
    },
    "Backtracking": {
        "n_queens": "Return all solutions to N-Queens problem (board visualizations).",
        "subset_sum": "Return all subsets of nums that sum to target.",
        "permute": "Return all permutations of a list of numbers.",
        "combine": "Return all combinations of k numbers from 1..n.",
        "solve_sudoku": "Solve a 9x9 Sudoku puzzle in-place, returns True if solved.",
        "generate_parentheses": "Generate all valid parentheses combinations for n pairs.",
        "letter_combinations": "Return all letter combinations from T9 phone keypad digits.",
    },
    "Data Structures": {
        "Trie": "Prefix tree with insert/search/starts_with methods.",
        "MinHeap": "Min-heap wrapper with push/pop/peek methods.",
        "UnionFind": "Disjoint set union with find/union/is_connected methods.",
    },
    "AI Assistant": {
        "respond_help": "AI-powered coding assistant that solves your DSA and Python questions.",
        "stack_overflow": "Search Stack Overflow for answers to your coding questions.",
    },
}


def show_commands():
    print("\n" + "=" * 60)
    print("  libbs \u2014 Available Commands")
    print("=" * 60)
    for category, funcs in COMMANDS.items():
        print(f"\n  [{category}]")
        print("  " + "-" * 56)
        for name, desc in funcs.items():
            print(f"    {name:<30} {desc}")
    print("\n" + "=" * 60)
    print("  Use show_command('name') for detailed help on any function.")
    print("=" * 60 + "\n")


def show_command(name):
    for category, funcs in COMMANDS.items():
        if name in funcs:
            print(f"\n  [{category}] {name}")
            print("  " + "-" * 50)
            print(f"    {funcs[name]}\n")
            return
    print(f"  Unknown command: '{name}'. Use show_commands() to list all.\n")
