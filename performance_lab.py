# 🔍 Problem 1: Find Most Frequent Element
# Given a list of integers, return the value that appears most frequently.
# If there's a tie, return any of the most frequent.
#
# Example:
# Input: [1, 3, 2, 3, 4, 1, 3]
# Output: 3

def most_frequent(numbers):
    if not numbers:
        return None

    counts = {}
    for number in numbers:
        counts[number] = counts.get(number, 0) + 1

    return max(counts, key=counts.get)


"""
Time and Space Analysis for Problem 1:
- Best-case: O(n). The loop visits every number, even if they are all equal.
- Worst-case: O(n^2) if many distinct numbers have the same hash.
- Average-case: O(n). Dictionary operations take O(1) on average,
  and finding the highest count checks at most n entries.
- Space complexity: O(k), where k is the number of distinct values.
  This can be O(n) if every number is different.
- Why this approach? A dictionary keeps one count for each distinct value.
- Could it be optimized? We could track the highest count inside the loop.
  That would skip the final scan but add a comparison to each iteration.
  The Big O time and space would stay the same.
"""


# 🔍 Problem 2: Remove Duplicates While Preserving Order
# Write a function that returns a list with duplicates removed but preserves order.
#
# Example:
# Input: [4, 5, 4, 6, 5, 7]
# Output: [4, 5, 6, 7]

def remove_duplicates(nums):
    seen = set()
    result = []

    for number in nums:
        if number not in seen:
            seen.add(number)
            result.append(number)

    return result


"""
Time and Space Analysis for Problem 2:
- Best-case: O(n). The loop checks every number, even if all are equal.
- Average-case: O(n). Checking and adding values in a set takes O(1)
  on average per item.
- Worst-case: O(n^2) if many distinct values have the same hash.
- Space complexity: O(k) for the set and O(k) for the result list,
  where k is the number of distinct values.
- Why this approach? The set makes membership checks fast. The list
  preserves the original order by storing each value on its first visit.
- Optimization and trade-off: The original version searched the result
  list for each value. With all distinct values, that took O(n^2) time.
  The set reduces this to O(n) on average, using O(k) extra space beyond
  the result list. The original version used O(1) extra space.
"""


# 🔍 Problem 3: Return All Pairs That Sum to Target
# Write a function that returns all unique pairs of numbers in the list that sum to a target.
# Order of output does not matter. Assume input list has no duplicates.
#
# Example:
# Input: ([1, 2, 3, 4], target=5)
# Output: [(1, 4), (2, 3)]

def find_pairs(nums, target):
    pairs = []

    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                pairs.append((nums[i], nums[j]))

    return pairs


"""
Time and Space Analysis for Problem 3:
- Best-case: O(n^2). The function checks every pair even if none match.
- Worst-case: O(n^2). The function checks n * (n - 1) / 2 pairs.
- Average-case: O(n^2). The number of checks depends only on the list size.
- Space complexity: O(1) extra space beyond the output. The output list
  uses O(p) space, where p is the number of matching pairs.
- Why this approach? Starting j at i + 1 checks each pair once and
  prevents an element from being paired with itself.
- Could it be optimized? For integer inputs, a set of previously seen
  values can find matching partners in O(n) average time. The trade-off
  is O(n) extra space for the set.
"""


# 🔍 Problem 4: Simulate List Resizing (Amortized Cost)
# Create a function that adds n elements to a list that has a fixed initial capacity.
# When the list reaches capacity, simulate doubling its size by creating a new list
# and copying all values over (simulate this with print statements).
#
# Example:
# add_n_items(6) → should print when resizing happens.

def add_n_items(n):
    capacity = 4
    items = [None] * capacity

    for index in range(n):
        if index == capacity:
            new_capacity = capacity * 2
            new_items = [None] * new_capacity

            for old_index in range(capacity):
                new_items[old_index] = items[old_index]

            print(f"Resizing from {capacity} to {new_capacity}")
            items = new_items
            capacity = new_capacity

        items[index] = index + 1

    return items[:n]


"""
Time and Space Analysis for Problem 4:
- Resizes happen when the array is full and another item needs to be
  added. Capacity grows from 4 to 8, then to 16, and so on.
- Best, worst, and average time for the full function: O(n).
  The function adds n items, and all resizes together take O(n) time.
- Worst-case time for one append: O(k) when k existing items must
  be copied into a larger array.
- Amortized time per append: O(1). The copy sizes grow as 4, 8, 16,
  and so on. Their sum is less than twice the largest copy.
- Space complexity: O(n). The backing array and returned list both
  use space proportional to n. A resize temporarily holds both arrays.
- Why double the capacity? It leaves room for more appends before
  the next copy. The trade-off is that some slots may remain unused.
- Could it be optimized? Since n is known, allocating n slots up
  front would avoid copying during growth. Doubling lets us model
  what happens when the final size is unknown.
"""


# 🔍 Problem 5: Compute Running Totals
# Write a function that takes a list of numbers and returns a new list
# where each element is the sum of all elements up to that index.
#
# Example:
# Input: [1, 2, 3, 4]
# Output: [1, 3, 6, 10]
# Because: [1, 1+2, 1+2+3, 1+2+3+4]

def running_total(nums):
    totals = []
    total = 0

    for number in nums:
        total += number
        totals.append(total)

    return totals


"""
Time and Space Analysis for Problem 5:
- Best-case: O(n). The function visits every number once.
- Worst-case: O(n). Each number is processed once, even if the
  list contains negative numbers or zeros.
- Average-case: O(n). Each iteration adds a number to the total
  and appends the result in O(1) amortized time.
- Space complexity: O(n) for the returned list and O(1) extra
  space beyond the output.
- Why this approach? Keeping the running total avoids adding
  the same numbers again for each position.
- Could it be optimized? The time is already O(n) because the
  function must produce n results. Updating the input list
  would save output space but would change the original list.
  The prompt requires returning a new list.
"""


if __name__ == "__main__":
    assert most_frequent([1, 3, 2, 3, 4, 1, 3]) == 3
    assert most_frequent([2, 2, 7, 7]) in (2, 7)
    assert most_frequent([-4]) == -4
    assert most_frequent([]) is None
    print("Problem 1 tests passed.")

    assert remove_duplicates([4, 5, 4, 6, 5, 7]) == [4, 5, 6, 7]
    assert remove_duplicates([]) == []
    assert remove_duplicates([3, 3, 3]) == [3]
    assert remove_duplicates([3, -1, 2]) == [3, -1, 2]
    print("Problem 2 tests passed.")
    
    assert set(find_pairs([1, 2, 3, 4], 5)) == {(1, 4), (2, 3)}
    assert set(find_pairs([-3, 0, 3, 6], 3)) == {(-3, 6), (0, 3)}
    assert find_pairs([1, 2, 3], 10) == []
    assert find_pairs([3], 6) == []
    assert find_pairs([], 5) == []
    print("Problem 3 tests passed.")

    assert add_n_items(0) == []
    assert add_n_items(4) == [1, 2, 3, 4]
    assert add_n_items(6) == [1, 2, 3, 4, 5, 6]
    print("Problem 4 tests passed.")

    assert running_total([1, 2, 3, 4]) == [1, 3, 6, 10]
    assert running_total([3, -5, 0, 2]) == [3, -2, -2, 0]
    assert running_total([7]) == [7]
    assert running_total([]) == []
    print("Problem 5 tests passed.")

