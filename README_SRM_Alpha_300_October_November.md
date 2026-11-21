# SRM Alpha 300 – Category B DSA Solutions & Complexity Notes
# October and November 2026 | Python | GitHub README

> This README explains the primary problem list from the two SRM Alpha 300 Category B PDFs. The PDFs provide problem titles and daily techniques, not the student's actual source code. The approaches and complexities below describe standard implementations that follow those techniques. **Update a row if your submitted code uses a different algorithm.**

## Table of contents
- [How to read complexity](#how-to-read-complexity)
- [Assignment rules followed](#assignment-rules-followed)
- [October 2026 – Arrays, Sorting and Binary Search](#october-2026--arrays-sorting-and-binary-search)
- [November 2026 – Strings](#november-2026--strings)
- [How to document each solution in the repository](#how-to-document-each-solution-in-the-repository)

## How to read complexity

| Symbol | Meaning |
|---|---|
| `n` | Number of elements or characters in the main input |
| `m` | Length of a second input |
| `u` | Number of distinct values/characters |
| `r` | Value-range size in counting sort |
| `O(1)` | Constant time or auxiliary space |
| `O(log n)` | Input range is repeatedly halved |
| `O(n)` | One or a constant number of full scans |
| `O(n log n)` | Typical efficient comparison sorting |
| `O(n^2)` | Nested scans or expansion over all substring centres |

**Space convention:** Auxiliary space is shown separately from the output when practical. If a problem returns a new list/string, output storage is noted in the explanation. Hash dictionaries/sets generally use `O(u)` or `O(n)` space. Python string construction may require `O(n)` output space.

## Assignment rules followed

- Use primitive `list`, `dict`, `set`, numeric and string types.
- Build frequency dictionaries manually; do not use `collections.Counter` or `defaultdict`.
- Implement sorting and binary search yourself; do not use `sorted()`, `.sort()` or `bisect`.
- Avoid reversal shortcuts such as `[::-1]` and `reversed()` where the daily task prohibits them.
- Build sliding-window counts incrementally instead of recounting every window.
- For every actual solution, record one edge case you initially missed, as required by the PDFs.

---

## October 2026 – Arrays, Sorting and Binary Search

**Overall focus:** array traversal, hashing, prefix sums, rotations, two pointers, sliding windows, manual sorting, binary search, and interval merging.

### October daily explanations

#### Day 1 – Array traversal + hashmap lookup

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Two Sum | Find two indices whose values add to the target. | Scan once; store each seen value and its index in a dictionary. For each value, look for target minus current value. | O(n) | O(n) |
| Contains Duplicate | Determine whether any value occurs more than once. | Track visited values in a set; a value already present proves a duplicate. | O(n) | O(n) |
| Single Number | Find the value that appears once when every other value appears twice. | XOR all values; equal pairs cancel because x XOR x is zero. | O(n) | O(1) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 2 – Array scan: min/max/reverse

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Find Max in Array | Return the largest array element. | Initialize the maximum with the first element and update it during one scan. | O(n) | O(1) |
| Second Largest Element in Array | Find the largest value strictly smaller than the maximum. | Maintain largest and second-largest values in one pass, updating both carefully. | O(n) | O(1) |
| Reverse Array | Reverse the elements in place. | Swap the left and right elements while moving two pointers toward the centre. | O(n) | O(1) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 3 – Hashmap counting

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Majority Element | Find the value occurring more than n/2 times. | Use Boyer–Moore voting: increase/decrease a candidate balance, then verify if required. | O(n) | O(1) |
| First Non-Repeating Element in Array | Return the first value whose frequency is one. | Build a frequency dictionary, then scan the original array to preserve first-occurrence order. | O(n) | O(n) |
| Count Frequencies of Array Elements | Count how many times each distinct value appears. | Increment a dictionary entry for every value in one traversal. | O(n) | O(u) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 4 – Running state in one pass

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Running Sum of 1D Array | Return cumulative sums from left to right. | Maintain a running total and append it after processing each element. | O(n) | O(n) |
| Max Consecutive Ones | Find the longest consecutive run of 1s. | Count the current run; reset on zero and update the maximum. | O(n) | O(1) |
| Best Time to Buy and Sell Stock | Maximize profit from one buy followed by one sell. | Track the minimum price seen so far and the best profit at each day. | O(n) | O(1) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 5 – Set membership + missing values

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Intersection of Two Arrays | Return values present in both arrays, usually without duplicates. | Build membership information from one array and scan the other, recording common unseen values. | O(n + m) average | O(n + u) |
| Missing Number | Find the missing value from the range 0 through n. | Use the expected arithmetic sum minus the actual sum, or XOR corresponding indices and values. | O(n) | O(1) |
| Find All Numbers Disappeared in an Array | Find values from 1..n that do not occur in the array. | Mark positions corresponding to encountered values in place, then collect unmarked positions. | O(n) | O(1) extra (excluding output) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 6 – Prefix sum basics

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Running Sum of 1D Array | Return cumulative sums from left to right. | Maintain a running total and append it after processing each element. | O(n) | O(n) |
| Find Pivot Index | Find an index where left sum equals right sum. | Compute total sum, maintain left sum, and compare left with total-left-current. | O(n) | O(1) |
| Range Sum Query - Immutable | Answer repeated inclusive range-sum queries. | Build prefix sums once; answer each query by subtracting the prefix before its left boundary. | O(n) build; O(1) per query | O(n) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 7 – Array rotation

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Rotate Array | Rotate an array right by k positions. | Reduce k modulo n, then reverse the whole array and the two resulting sections. | O(n) | O(1) |
| Rotate Array by K Steps (in-place) | Move every element k positions to the right without extra array storage. | Use the three-reversal method after normalizing k modulo array length. | O(n) | O(1) |
| Reverse Array in Groups | Reverse each consecutive block of up to k elements. | Walk block starts and reverse each block with two pointers. | O(n) | O(1) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 8 – Two pointers from ends

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Valid Palindrome | Check whether text reads the same forward and backward after ignoring specified characters/case. | Move pointers inward, skip non-alphanumeric characters, compare normalized characters. | O(n) | O(1) |
| Reverse String | Reverse a character array in place. | Swap characters at both ends and move pointers inward. | O(n) | O(1) |
| Reverse Vowels of a String | Reverse only the vowels while keeping other characters fixed. | Use two pointers; advance to vowels and swap the pair found. | O(n) | O(1) extra (or O(n) if constructing a new string) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 9 – Two pointers, read + write

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Move Zeroes | Move all zeroes to the end while preserving nonzero order. | Use a write pointer to place each nonzero value, then fill remaining positions with zero. | O(n) | O(1) |
| Remove Duplicates from Sorted Array | Remove duplicates in place and return the count of unique values. | Use a read pointer and a write pointer; write a value only when it differs from the last kept value. | O(n) | O(1) |
| Remove Element | Remove every occurrence of a target in place and return the new length. | Copy each non-target value to the next write position. | O(n) | O(1) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 10 – Merge with two pointers

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Merge Sorted Array | Merge two sorted arrays into the first array when it has enough trailing capacity. | Compare from the ends and write the larger value backward to avoid overwriting unread elements. | O(m+n) | O(1) extra |
| Squares of a Sorted Array | Return squares in nondecreasing order from a sorted array that may contain negatives. | Compare absolute values at both ends and fill the output from right to left. | O(n) | O(n) |
| Sort Array By Parity | Place even values before odd values. | Partition with two pointers, swapping an odd value on the left with an even value on the right. | O(n) | O(1) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 11 – Fixed-size sliding window

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Maximum Average Subarray I | Find the maximum average among all contiguous windows of length k. | Calculate the first window sum, then slide by adding the incoming value and removing the outgoing value. | O(n) | O(1) |
| Max Sum Subarray of Size K | Find the largest sum of any contiguous subarray of length k. | Maintain one running window sum rather than recomputing each window. | O(n) | O(1) |
| Mean of Array After Removing Some Elements | Compute the mean after removing the required smallest and largest portions. | Order the values using the required manually implemented sort, then sum only the retained middle range. | O(n log n) with merge sort | O(n) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 12 – Variable-size sliding window

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Minimum Size Subarray Sum | Find the shortest contiguous subarray whose sum is at least a target. | For positive values, expand the right edge and shrink the left edge while the sum remains sufficient. | O(n) | O(1) |
| Longest Subarray with Sum K | Find the longest contiguous subarray whose sum equals k. | For general integers, store the earliest index of each prefix sum and look for prefix-k. | O(n) average | O(n) |
| Fruit Into Baskets | Find the longest contiguous segment containing at most two distinct values. | Expand a window with a frequency dictionary; shrink until at most two keys remain. | O(n) average | O(1) (at most two active keys) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 13 – Sliding window + hashmap

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Contains Duplicate II | Check whether equal values occur within distance k. | Store the most recent index of each value and compare index differences. | O(n) average | O(n) |
| Find All Anagrams in a String | Find every start index where a substring is an anagram of the pattern. | Maintain character-frequency counts for a fixed-size window and update counts as it slides. | O(n + alphabet) | O(alphabet) |
| Permutation in String | Determine whether any substring of s1 is a permutation of s2. | Use a fixed-size sliding window and compare/update character counts. | O(n + alphabet) | O(alphabet) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 14 – Window + condition tracking

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Max Consecutive Ones III | Find the longest window containing at most k zeroes. | Expand the window, count zeroes, and move the left pointer while the count exceeds k. | O(n) | O(1) |
| Longest Repeating Character Replacement | Find the longest substring that can become one repeated character using at most k replacements. | Maintain window frequencies and the maximum count; shrink when replacements needed exceed k. | O(n) | O(alphabet) |
| Longest Substring Without Repeating Characters | Find the longest substring containing no repeated character. | Maintain last-seen positions and move the sliding-window left boundary after duplicates. | O(n) average | O(u) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 15 – Bubble sort

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Bubble Sort | Sort values by repeatedly swapping adjacent out-of-order pairs. | Use nested passes; the largest unsorted value moves to the end on each pass. | O(n^2) | O(1) |
| Bubble Sort with Early-Exit Optimization | Sort using bubble sort but stop if a pass makes no swaps. | Track whether any swap occurred in a pass; no swaps means the array is sorted. | Best O(n); worst O(n^2) | O(1) |
| Sort Array By Parity (using bubble) | Partition even values before odd values using the day's bubble-sort practice. | Perform adjacent swaps whenever an odd value precedes an even value. | O(n^2) | O(1) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 16 – Selection sort

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Selection Sort | Sort by repeatedly selecting the smallest remaining element. | For each position, scan the remaining suffix for its minimum and swap it into place. | O(n^2) | O(1) |
| Find K Smallest Elements (using selection) | Return the k smallest values. | Perform only the first k selection-sort passes and collect the selected values. | O(nk) | O(1) extra (excluding output) |
| Sort Characters By Frequency (manual) | Arrange characters by descending occurrence count. | Build a frequency dictionary, then use the prescribed manual sorting method on distinct characters or frequency groups. | O(n + u log u) with merge sort | O(n + u) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 17 – Insertion sort

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Insertion Sort | Sort by inserting each new value into the already sorted left portion. | Save the current value, shift larger preceding values right, and insert it in the gap. | Best O(n); worst O(n^2) | O(1) |
| Insertion Sort on Nearly-Sorted Array | Sort an array where elements are only a small distance from their final positions. | Use insertion sort; each element shifts only across nearby larger elements. | O(n + I), worst O(n^2) | O(1) |
| Sort Array with 3 Elements (0,1,2) | Sort an array containing only 0, 1 and 2. | Use three-way partitioning or count the three values and rewrite the array. | O(n) | O(1) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 18 – Merge sort

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Merge Sort | Sort an array by recursively splitting and merging sorted halves. | Divide until single-element ranges, then merge two sorted halves with temporary storage. | O(n log n) | O(n) |
| Merge Two Sorted Arrays (merge helper) | Combine two already sorted arrays into one sorted result. | Use two pointers to select the smaller next value, then append leftovers. | O(m+n) | O(m+n) |
| Count Inversions in Array | Count pairs i<j for which arr[i]>arr[j]. | During merge sort, when a right-half value precedes remaining left values, add the number of remaining left values. | O(n log n) | O(n) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 19 – Quick sort

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Quick Sort | Sort an array using partition around a pivot. | Partition values around a pivot and recursively sort the two partitions. | Average O(n log n); worst O(n^2) | Average O(log n) recursion; worst O(n) |
| Quick Sort with 3-way Partition | Sort efficiently when many values equal the pivot. | Partition into less-than, equal-to and greater-than pivot regions; recurse only on outer regions. | Average O(n log n); worst O(n^2) | Average O(log n) recursion |
| Kth Largest Element in Array (partition only) | Find the kth largest value without fully sorting the array. | Use quickselect partitioning and continue only in the side containing target index n-k. | Average O(n); worst O(n^2) | Average O(1) auxiliary; worst O(n) recursion if recursive |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 20 – Counting sort

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Counting Sort | Sort integers in a bounded value range. | Count each value, then write values back in count order. | O(n+r) | O(r) |
| Sort Colors (Dutch flag, counting-style) | Sort an array containing only 0, 1 and 2. | Count occurrences of each color, then overwrite the array in order. | O(n) | O(1) |
| Sort an Array of 0s and 1s | Group zeroes before ones. | Count zeroes or use two-pointer partitioning, then rewrite/swap in place. | O(n) | O(1) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 21 – Sorting consolidation + Dutch flag

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Sort Colors (3-way partition) | Sort 0, 1 and 2 in one pass. | Use low, mid and high pointers to maintain the three Dutch-national-flag regions. | O(n) | O(1) |
| Wiggle Sort I | Rearrange values so adjacent elements alternate <= and >=. | Scan once and swap adjacent values whenever the required alternating relation is violated. | O(n) | O(1) |
| Sort Array by Increasing Frequency | Order values by ascending frequency, breaking ties by descending value when required. | Count frequencies, then manually sort distinct values by (frequency, tie-break value), and expand counts. | O(n + u log u) | O(n + u) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 22 – Classic binary search

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Binary Search | Find a target in a sorted array. | Compare the middle value and discard the half that cannot contain the target. | O(log n) | O(1) iterative |
| Search Insert Position | Return the target index or the position where it belongs in sorted order. | Use lower-bound binary search for the first element greater than or equal to target. | O(log n) | O(1) |
| First Bad Version | Find the first bad version using a monotonic good/bad predicate. | Binary-search the first index for which the predicate reports bad. | O(log n) | O(1) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 23 – Binary search on answer

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Sqrt(x) | Return the integer floor of the square root. | Binary-search the largest integer whose square does not exceed x. | O(log x) | O(1) |
| Guess Number Higher or Lower | Find a hidden number using higher/lower feedback. | Binary-search the candidate range and keep the half consistent with the feedback. | O(log n) | O(1) |
| Valid Perfect Square | Check whether a nonnegative integer is a perfect square. | Binary-search an integer root and compare its square with the input. | O(log n) | O(1) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 24 – Binary search: first/last occurrence

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Find First and Last Position in Sorted Array | Find the first and last index of a target in sorted data. | Run lower-bound and upper-bound binary searches independently. | O(log n) | O(1) |
| Count Occurrences of Element in Sorted Array | Count target occurrences in sorted data. | Find the first position and the position immediately after the last occurrence; subtract. | O(log n) | O(1) |
| Floor and Ceiling in Sorted Array | Find the greatest value <= target and the smallest value >= target. | Use binary-search boundary positions and inspect neighboring values. | O(log n) | O(1) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 25 – Peak + mountain binary search

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Find Peak Element | Find an element greater than its neighbors. | Compare mid with mid+1; move toward the rising slope until a peak remains. | O(log n) | O(1) |
| Peak Index in a Mountain Array | Find the maximum index in a strictly increasing-then-decreasing array. | Binary-search the slope by comparing adjacent values. | O(log n) | O(1) |
| Find in Mountain Array | Find a target in a mountain array. | Find the peak, binary-search the increasing half, then search the decreasing half in reverse order. | O(log n) | O(1) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 26 – Binary search on rotated array

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Search in Rotated Sorted Array | Find a target in a rotated sorted array with distinct values. | At each step identify which half is sorted and decide whether target lies in it. | O(log n) | O(1) |
| Find Minimum in Rotated Sorted Array | Find the smallest value in a rotated sorted array. | Compare middle with right boundary to identify the half containing the minimum. | O(log n) | O(1) |
| Find Rotation Count in Sorted Array | Determine how many right rotations were applied. | Find the index of the minimum element using binary search; that index is the rotation count for the standard convention. | O(log n) | O(1) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 27 – Binary search in 2D matrix

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Search a 2D Matrix | Search a target in a matrix whose rows and flattened order are sorted. | Treat the matrix as a virtual 1D array and convert mid to row=mid//cols and col=mid%cols. | O(log(rows*cols)) | O(1) |
| Row with Maximum Ones | Find the row containing the most ones in a row-wise sorted binary matrix. | Use binary search for the first one in each row, or a top-right staircase scan. | O(rows log cols) or O(rows+cols) | O(1) |
| Peak Element in 1D Array | Find an array element greater than its adjacent elements. | Use binary search on the slope, moving toward the side that rises. | O(log n) | O(1) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 28 – Binary search on condition

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Capacity to Ship Packages Within D Days | Find the minimum ship capacity that ships packages in order within D days. | Binary-search capacity; a greedy feasibility scan counts the days needed for each candidate. | O(n log S) | O(1) |
| Koko Eating Bananas | Find the minimum integer eating speed that finishes all piles within h hours. | Binary-search speed; calculate required hours using integer ceiling division for every pile. | O(n log M) | O(1) |
| Allocate Minimum Pages (GFG) | Allocate contiguous book ranges to students while minimizing the maximum pages assigned. | Binary-search the allowed maximum and greedily count students needed under that limit. | O(n log S) | O(1) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 29 – Sort + merge intervals

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Merge Intervals | Combine all overlapping intervals. | Sort by start using the required manual sort, then scan and extend the last merged interval when overlap occurs. | O(n log n) | O(n) |
| Insert Interval | Insert one interval into an already sorted, non-overlapping interval list and merge if needed. | Append intervals before it, merge overlaps, then append remaining intervals. | O(n) | O(n) output |
| Non-overlapping Intervals | Remove the minimum number of intervals so the rest do not overlap. | Sort by end time and greedily keep the interval that finishes earliest. | O(n log n) | O(n) if sorting copy; O(1) extra if in-place sort |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 30 – Sort + binary search combo

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Longest Consecutive Sequence | Find the length of the longest run of consecutive integer values, regardless of input order. | Use a set; start counting only at values with no predecessor, then walk forward. | O(n) average | O(n) |
| 3Sum (sorted + two-pointer) | Find unique triplets whose sum is zero. | Sort manually; fix one index and use two pointers for the remaining pair, skipping duplicates. | O(n^2) after O(n log n) sort | O(n) for merge-sort workspace plus output |
| Two Sum II - Input Array Is Sorted | Find two indices in a sorted array whose values sum to target. | Move left or right pointer based on whether the current sum is too small or too large. | O(n) | O(1) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

---

## November 2026 – Strings

**Overall focus:** character transformation, frequency counting, palindrome checks, reversal, rotation, compression, isomorphism, pattern matching, sliding windows, prefix counts, sorting, and encoding.

### November daily explanations

#### Day 1 – Length, concatenation and basic string operations

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Length of Last Word | Return the length of the final word, ignoring trailing spaces. | Scan backward over trailing spaces, then count characters until the preceding space or start. | O(n) | O(1) |
| Longest Common Prefix | Find the longest prefix shared by every string. | Use the first string as a candidate and compare each character position across all strings. | O(total characters compared) | O(1) extra |
| Count and Say | Generate the nth term by describing consecutive runs in the previous term. | Build each next term by scanning runs, counting equal adjacent digits and appending count plus digit. | O(L_n * n) upper-bound style; proportional to total generated characters | O(L_n) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 2 – Character transformation

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| To Lower Case | Convert uppercase English letters to lowercase. | Walk each character; for ASCII uppercase letters, shift its code by the alphabet offset and append it. | O(n) | O(n) output |
| Capitalize the Title | Lowercase words, then capitalize words meeting the problem's length rule. | Scan words and build the result using manual character conversion and a list buffer. | O(n) | O(n) output |
| Defanging an IP Address | Replace each dot in an address with the required bracketed-dot sequence. | Walk characters and append replacement characters when a dot is found. | O(n) | O(n) output |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 3 – Character frequency counting

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Valid Anagram | Check whether two strings contain exactly the same character counts. | Reject unequal lengths, count characters in one dictionary, then decrement using the other string. | O(n) | O(u) |
| Group Anagrams | Group words that are anagrams of one another. | Create a canonical frequency signature for each word and use it as a dictionary key for its group. | O(total characters + sorting/signature cost) | O(total input characters) |
| First Unique Character in a String | Return the index of the first character appearing exactly once. | Count all characters, then scan from left to right for the first count of one. | O(n) | O(u) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 4 – Compare character counts across strings

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Ransom Note | Check whether magazine characters can construct the ransom note. | Count magazine characters, then consume one count for every required note character. | O(m+n) | O(u) |
| Find Common Characters | Return characters common to every word, including repeated occurrences. | Build frequency counts for each word and maintain the minimum count for each character. | O(total characters) | O(alphabet) plus output |
| Jewels and Stones | Count stones whose characters occur in the jewel set. | Build a membership set/dictionary from jewels and scan stones once. | O(J+S) average | O(distinct jewels) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 5 – Palindromes with two pointers

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Valid Palindrome | Check whether text reads the same forward and backward after ignoring specified characters/case. | Move pointers inward, skip non-alphanumeric characters, compare normalized characters. | O(n) | O(1) |
| Palindrome Number | Check whether an integer reads the same forward and backward. | Reverse half the digits arithmetically and compare the halves; avoid converting to a string if required. | O(log10 n) | O(1) |
| Count Palindromic Substrings | Count every substring that is a palindrome. | Expand around each odd and even centre, counting each successful expansion. | O(n^2) | O(1) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 6 – Palindrome variants

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Valid Palindrome II (allow 1 deletion) | Check whether deleting at most one character can make the string a palindrome. | Use two pointers; at the first mismatch, test the two possible ranges that skip one side. | O(n) | O(1) |
| Longest Palindrome (count chars) | Find the maximum palindrome length constructible from the available characters. | Add the largest even contribution from each frequency and use one odd character in the centre if available. | O(n) | O(u) |
| Palindrome Permutation | Check whether a string's characters can be rearranged into a palindrome. | Count frequencies; at most one character may have an odd count. | O(n) | O(u) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 7 – Character classification

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Check if the Sentence Is Pangram | Check whether every alphabet letter appears at least once. | Mark encountered letters in a fixed-size boolean/count structure and verify all alphabet positions. | O(n) | O(1) |
| Number of Segments in a String | Count non-empty groups of characters separated by spaces. | Scan characters and count transitions from a separator to a non-space character. | O(n) | O(1) |
| Count Vowels and Consonants | Count vowel and consonant letters according to the stated character rules. | Scan characters, normalize case if needed, and classify alphabetic characters into vowels or consonants. | O(n) | O(1) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 8 – Reverse operations

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Reverse Words in a String | Reverse the order of words while applying the required whitespace normalization. | Parse words, then write them in reverse order using a buffer; do not reverse characters within each word. | O(n) | O(n) |
| Reverse String II | Reverse the first k characters in every 2k-character block. | Walk blocks of size 2k and reverse only the first k positions of each block. | O(n) | O(1) extra if mutable character array; otherwise O(n) output |
| Reverse Only Letters | Reverse alphabetic characters while non-letters stay in their original positions. | Use two pointers, skip non-letters, and swap letters found at both ends. | O(n) | O(n) output (or O(1) with mutable array) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 9 – Reverse by chunks / per word

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Reverse Words in a String III | Reverse the characters of each word but keep word order unchanged. | Find each word boundary and reverse characters within that range. | O(n) | O(n) output |
| Reverse Prefix of Word | Reverse the prefix ending at the first occurrence of a specified character. | Find the first matching index and reverse the range from zero through that index. | O(n) | O(n) output (or O(1) mutable) |
| Reverse Vowels of a String | Reverse only the vowels while keeping other characters fixed. | Use two pointers; advance to vowels and swap the pair found. | O(n) | O(1) extra (or O(n) if constructing a new string) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 10 – Split, trim and rejoin

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Length of Last Word | Return the length of the final word, ignoring trailing spaces. | Scan backward over trailing spaces, then count characters until the preceding space or start. | O(n) | O(1) |
| Shortest Distance to a Character | For each index, return distance to the nearest occurrence of a target character. | Perform a left-to-right pass for the nearest target on the left and a right-to-left pass for the nearest on the right; take the minimum. | O(n) | O(n) output |
| Goal Parser Interpretation | Expand encoded tokens into their specified text. | Scan the command and recognize each token, appending its decoded form to a buffer. | O(n) | O(n) output |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 11 – String rotation

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Rotate String | Determine whether one string is a rotation of another. | Check equal lengths, then perform a manual substring/pattern search over the conceptual doubled string. | O(n^2) naive search; O(n) with KMP | O(n) |
| Shift 2D Grid (as string chars) | Shift every matrix element k positions to the right in row-major order. | Map each cell to a flattened index, calculate its shifted destination modulo total cells, and map back to row/column. | O(rows*cols) | O(rows*cols) output |
| Rotate String by K | Rotate a string by k positions. | Normalize k modulo string length and map each output position to its source index; build output once. | O(n) | O(n) output |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 12 – String compression + encoding

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| String Compression | Replace consecutive repeated characters with the character and its run length, writing in place when required. | Use read/write pointers; count each run and write its character and count digits. | O(n) | O(1) extra for in-place character array |
| Encode and Decode Strings (basic) | Convert a list of strings into one unambiguous string and recover the original list. | Prefix each string with its length and a delimiter; decoder reads the length before consuming that many characters. | O(total encoded characters) | O(total encoded characters) |
| Count and Say | Generate the nth term by describing consecutive runs in the previous term. | Build each next term by scanning runs, counting equal adjacent digits and appending count plus digit. | O(L_n * n) upper-bound style; proportional to total generated characters | O(L_n) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 13 – Isomorphism / bijective mapping

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Isomorphic Strings | Check whether characters in one string map one-to-one to characters in another. | Maintain forward and reverse dictionaries; reject conflicting mappings. | O(n) | O(u) |
| Word Pattern | Check whether each pattern character maps consistently and uniquely to a word. | Split the sentence into words and maintain character-to-word and word-to-character dictionaries. | O(n + total word characters) | O(u) |
| Find and Replace Pattern | Return words sharing the same one-to-one character mapping pattern. | For each word, compare its forward and reverse mappings against the pattern. | O(total characters across words) | O(pattern alphabet) per word |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 14 – Common prefix / suffix

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Longest Common Prefix | Find the longest prefix shared by every string. | Use the first string as a candidate and compare each character position across all strings. | O(total characters compared) | O(1) extra |
| Longest Common Suffix | Find the longest ending sequence shared by all strings. | Compare characters from the ends of the strings until a mismatch or a string boundary. | O(total compared characters) | O(1) extra |
| Check If Prefix of String | Determine whether a given string is a prefix of another string. | Compare the candidate prefix against the beginning of the source character by character. | O(p) | O(1) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 15 – Naive pattern matching

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Find the Index of the First Occurrence (strStr) | Find the first starting index of a pattern in a text. | Try each valid starting position and compare pattern characters with a nested loop. | O(n*m) | O(1) |
| Repeated Substring Pattern | Check whether a string can be formed by repeating a shorter substring. | Try candidate block lengths that divide n and compare each character with its modulo-indexed block character. | O(n^2) | O(1) |
| Rotate String (via substring match) | Solve the task described by this problem title; confirm exact input/output rules on the linked problem statement. | Use the day's designated technique and justify it against the input constraints. The exact implementation determines the final complexity. | Depends on implementation | Depends on implementation |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 16 – Sliding window on strings

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Longest Substring Without Repeating Characters | Find the longest substring containing no repeated character. | Maintain last-seen positions and move the sliding-window left boundary after duplicates. | O(n) average | O(u) |
| Longest Repeating Character Replacement | Find the longest substring that can become one repeated character using at most k replacements. | Maintain window frequencies and the maximum count; shrink when replacements needed exceed k. | O(n) | O(alphabet) |
| Find All Anagrams in a String | Find every start index where a substring is an anagram of the pattern. | Maintain character-frequency counts for a fixed-size window and update counts as it slides. | O(n + alphabet) | O(alphabet) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 17 – Prefix sum on strings

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Number of Vowels in Substring Ranges (prefix-count) | Answer vowel-count queries for multiple substring ranges. | Build prefix vowel counts; each query subtracts the prefix before its left endpoint. | O(n+q) | O(n) |
| Count Vowel Substrings of a String | Count substrings made only of vowels that contain all required distinct vowels. | Scan vowel-only runs and track which vowels are present; count valid windows/substrings. | O(n) for bounded alphabet with sliding-window counts; naive variants can be O(n^2) | O(1) alphabet state |
| Prefix Scores of Strings | For each word, sum the number of words sharing each of its prefixes. | Build a prefix trie or prefix-count dictionary, then sum counts along each word's prefixes. | O(total characters) average | O(total characters) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 18 – Sort on strings

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Sort Characters By Frequency | Solve the task described by this problem title; confirm exact input/output rules on the linked problem statement. | Use the day's designated technique and justify it against the input constraints. The exact implementation determines the final complexity. | Depends on implementation | Depends on implementation |
| Reorganize String | Rearrange characters so equal characters are never adjacent. | Count frequencies, then greedily place the most frequent remaining character in alternating positions or use a max-priority structure; follow the assignment's allowed manual implementation. | O(n log u) with manual heap/sort; O(n+u log u) with frequency sorting | O(n+u) |
| Custom Sort String | Reorder characters in s according to the order specified by another string. | Count s characters, emit them in the order string's sequence, then append remaining characters. | O(n + alphabet + /order/) | O(u) plus output |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 19 – Binary search / comparison on strings

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Find Smallest Letter Greater Than Target | Find the smallest character strictly greater than target in a sorted character array, wrapping around if needed. | Use upper-bound binary search and return the first qualifying character or the first array character after wraparound. | O(log n) | O(1) |
| Longest Word in Dictionary Through Deleting | Find the longest dictionary word obtainable by deleting characters from a source string. | For each candidate, test whether it is a subsequence using two pointers; choose longest then lexicographically smallest as specified. | O(total candidate characters + candidates*source length) straightforward | O(1) extra |
| Lexicographic Smaller String Comparison | Compare strings in dictionary order and determine which is smaller. | Walk corresponding characters until the first mismatch; if all shared characters match, the shorter string is smaller. | O(min(n,m)) | O(1) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 20 – Minimum window + target cover

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Minimum Window Substring | Find the shortest substring containing all required target characters with multiplicity. | Use two frequency dictionaries and a sliding window; expand until all requirements are met, then shrink while valid. | O(n+m) average | O(u) |
| Substrings of Size Three with Distinct Chars | Return/count length-three windows whose characters are all different. | Slide a fixed window of three and compare its three character values. | O(n) | O(1) |
| Longest Nice Substring | Find the longest substring where every letter present has both uppercase and lowercase forms. | Use divide-and-conquer: find a character missing its opposite case and recurse on segments split at that character. | O(n^2) worst case | O(n) recursion |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 21 – String + array hybrid

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Count Items Matching a Rule | Count items whose selected attribute equals a requested value. | Identify the attribute position from the rule key and scan all items, comparing that field. | O(n) | O(1) |
| Count Words in a String | Count words according to the problem's separator rules. | Scan for transitions from separators to non-separator characters. | O(n) | O(1) |
| Buddy Strings | Check whether swapping exactly two positions can make two strings equal. | If strings are equal, require a duplicate character; otherwise record mismatched positions and test cross-equality. | O(n) | O(u) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 23 – String comparison patterns

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Determine if Two Strings Are Close | Check whether two strings can be transformed using the allowed character operations. | Verify identical character sets and matching multisets of character frequencies. | O(n+m+u log u) if frequency values are sorted manually | O(u) |
| Minimum Changes to Make Alternating Binary String | Find the fewest flips needed to make a binary string alternate. | Compare the string against both valid alternating patterns and take the smaller mismatch count. | O(n) | O(1) |
| Check If One String Swap Can Make Strings Equal | Check whether at most one swap in one string can make the strings equal. | Collect mismatched positions; accept zero mismatches or exactly two cross-matching mismatches. | O(n) | O(1) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 24 – Palindrome depth: expand around center

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Longest Palindromic Substring (expand around center) | Find the longest contiguous palindrome. | Expand from every odd and even centre and remember the longest range. | O(n^2) | O(1) extra |
| Palindromic Substrings (count) | Count all palindromic substrings. | Expand around each odd/even centre and increment for every successful expansion. | O(n^2) | O(1) |
| Shortest Palindrome (easy approach) | Add the fewest characters to the front to make the string a palindrome. | Find the longest palindromic prefix, then prepend the reverse of the remaining suffix; naive prefix checks can be quadratic. | O(n^2) naive | O(n) output |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 25 – Encoding + base conversion

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Convert a Number to Hexadecimal | Convert an integer to its hexadecimal representation. | Repeatedly take remainder modulo 16, map the remainder to a hexadecimal digit, divide by 16, then reverse the collected digits manually. | O(log n) | O(log n) output |
| Add Binary | Add two binary strings and return their binary sum. | Walk both strings from right to left, adding digits and carry; append result bits then reverse manually. | O(max(n,m)) | O(max(n,m)) output |
| Add Strings (numeric strings) | Add two non-negative integers represented as decimal strings without converting them to integers. | Add digits from right to left with carry and build the result in reverse order. | O(max(n,m)) | O(max(n,m)) output |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 26 – Groupby-style scanning

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Longest Nice Substring | Find the longest substring where every letter present has both uppercase and lowercase forms. | Use divide-and-conquer: find a character missing its opposite case and recurse on segments split at that character. | O(n^2) worst case | O(n) recursion |
| Count Substrings with Only One Distinct Letter | Count substrings consisting of repetitions of a single character. | For each maximal run of length r, add r*(r+1)//2. | O(n) | O(1) |
| Max Consecutive Characters | Find the longest run of identical adjacent characters. | Track the current run length and update the maximum whenever the character changes. | O(n) | O(1) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 27 – Character frequency + sorting

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Sort Characters By Frequency | Solve the task described by this problem title; confirm exact input/output rules on the linked problem statement. | Use the day's designated technique and justify it against the input constraints. The exact implementation determines the final complexity. | Depends on implementation | Depends on implementation |
| Rearrange Characters to Make Target String | Find how many copies of target can be constructed from source characters. | Count source and target frequencies; the answer is the minimum source_count//target_count over target characters. | O(n+m) | O(u) |
| Reorganize String | Rearrange characters so equal characters are never adjacent. | Count frequencies, then greedily place the most frequent remaining character in alternating positions or use a max-priority structure; follow the assignment's allowed manual implementation. | O(n log u) with manual heap/sort; O(n+u log u) with frequency sorting | O(n+u) |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 28 – String + binary search hybrid

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Longest Word With All Prefixes Present | Find the longest word for which every non-empty prefix is also in the word list. | Build a set/trie of words and verify every prefix; break ties lexicographically as required. | O(total characters) average with prefix set | O(total characters) |
| Check If a Word Occurs As Prefix of Any Word | Find the position of the first sentence word that begins with a search word. | Scan words in order and compare the search string with the beginning of each word. | O(total characters scanned) | O(1) extra if scanning in place |
| Find Smallest String with K Vowels | Construct/find the lexicographically smallest string satisfying the specified vowel-count constraint. | Use the question's fixed length and vowel quota; greedily place the smallest permitted characters while reserving enough positions for required vowels. | O(n) | O(n) output |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 29 – Review selected by learner

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Choose from weakest string pattern · 1 | Re-solve a problem from the string pattern you find most difficult. | Select a specific previously studied problem; explain its pattern, implement it from primitives, and record the failed edge case that caused difficulty. | Depends on selected problem | Depends on selected problem |
| Choose from weakest string pattern · 2 | Re-solve a problem from the string pattern you find most difficult. | Select a specific previously studied problem; explain its pattern, implement it from primitives, and record the failed edge case that caused difficulty. | Depends on selected problem | Depends on selected problem |
| Choose from weakest string pattern · 3 | Re-solve a problem from the string pattern you find most difficult. | Select a specific previously studied problem; explain its pattern, implement it from primitives, and record the failed edge case that caused difficulty. | Depends on selected problem | Depends on selected problem |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

#### Day 30 – String / linked-list bridge

| Problem | What the question asks | Approach and reason for using it | Time | Auxiliary space |
|---|---|---|---:|---:|
| Palindrome Linked List (preview) | Check whether linked-list values form a palindrome. | Find the midpoint with slow/fast pointers, reverse the second half in place, compare both halves, and optionally restore links. | O(n) | O(1) |
| Reverse String (one more time) | Reverse a string or character sequence. | Use two pointers and swap inward; if strings are immutable, build a reversed output buffer manually. | O(n) | O(1) for mutable array; O(n) for new string |
| Compare Version Numbers | Compare dotted version strings by numeric component. | Parse each dot-separated component manually, compare corresponding integer values, and treat missing components as zero. | O(n+m) | O(n+m) if storing components; O(1) extra with streaming parser |

**Edge-case check:** test the boundary cases listed in each problem's explanation and add the specific case you missed during your first attempt to that problem's own README.

---

## How to document each solution in the repository

Create one folder per problem (or one Python file per problem) and include a short README beside the code. Use this template:

```markdown
# Problem Name

## Problem statement
Explain the input, required output, and important constraints in your own words.

## Approach
1. Identify the pattern (hashmap / two pointers / sliding window / sorting / binary search).
2. Explain the important variables and the order of operations.
3. Explain why this technique avoids unnecessary repeated work.

## Complexity
| Type | Complexity | Reason |
|---|---|---|
| Time | O(...) | Explain how many times the input is scanned. |
| Space | O(...) | Explain the extra dictionary/list/recursion storage. |

## Edge case
- Input that failed or was missed in the first attempt:
- How the code handles it:

## Code
```python
# Your final Python solution
```
```

## Important notes

1. The same problem can have different complexities depending on the implementation. For example, `Two Sum` with a dictionary is average `O(n)` time and `O(n)` space, while checking every pair is `O(n^2)` time and `O(1)` auxiliary space.
2. Binary-search solutions require sorted input or a monotonic decision condition. State that precondition in the problem README.
3. Sliding-window solutions with a sum condition generally require non-negative/positive values for the usual shrink-while-valid logic. For arrays with arbitrary negative values, use a prefix-sum/hashmap approach where appropriate.
4. Sorting-based solutions must include the cost of the manually implemented sort. For example, sorting before a two-pointer solution usually makes the total `O(n log n)` or `O(n^2)`, depending on the subsequent scan.
5. The November plan contains repeated problems (for example, `Longest Common Prefix`, `Count and Say`, `Length of Last Word`, and `Longest Nice Substring`). Reuse the concept, but document the particular day's required technique.
6. November Day 22 and October Day 31 are pen-and-paper test days, not additional primary coding days. November Day 29 contains three learner-selected review problems, so their complexity depends on the chosen problems.

## Source documents

- `SRM_Alpha_300_CategoryB_October_DSA (1).pdf` – October 2026, 90 primary problems across 30 coding days; October 31 is the pen-and-paper test.
- `SRM_Alpha_300_CategoryB_November_DSA.pdf` – November 2026, 87 primary problems across 29 coding days; November 22 is the pen-and-paper test.

---

**GitHub tip:** Keep the solution code and this explanation together. After testing your code, replace any estimated complexity above with the complexity of your actual implementation and add the edge case you personally missed.
