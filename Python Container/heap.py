# The standard and most efficient technique to simulate a max heap with heapq is to store the negated values of the elements.

import heapq

# Start with an empty list which will serve as our heap
heap = []

# 1. Create Operations

# heappush(heap, item): Adds an item while maintaining the heap property
heapq.heappush(heap, 4)
heapq.heappush(heap, 1) # This is the smallest, will move to index 0
heapq.heappush(heap, 7)
heapq.heappush(heap, 3)

# heapify(x): Transforms an existing list into a heap IN-PLACE
data_list = [9, 0, 5, 2, 8]
heapq.heapify(data_list)
print(f"List after heapify: {data_list}")
current_heap = data_list # Renaming for consistency

# 2. Read Operations

# heap[0]: Accesses the smallest item (the root)
print(f"Smallest item in the current heap: {current_heap[0]}")

# nsmallest(n, iterable, key=None): Returns a list of the n smallest items
print(f"3 smallest items: {heapq.nsmallest(3, current_heap)}")

# nlargest(n, iterable, key=None): Returns a list of the n largest items
print(f"2 largest items: {heapq.nlargest(2, current_heap)}")

# 3. Update Operations (Combined Push/Pop)
# heapreplace(heap, item): Pop smallest, then push new item (efficient)
# Current smallest is 0. We replace it with 6.
smallest_removed = heapq.heapreplace(current_heap, 6)
print(f"Item removed (smallest): {smallest_removed}")

# heappushpop(heap, item): Push new item, then pop smallest (efficient)
# Current smallest is 2. We push 1, which becomes the new smallest and gets popped immediately.
smallest_removed_again = heapq.heappushpop(current_heap, 1)
print(f"Item removed (smallest): {smallest_removed_again}")
print(f"Heap after push(1) then pop: {current_heap}")

# 4. Delete Operation
# heappop(heap): Removes and returns the smallest item
popped_item = heapq.heappop(current_heap)
print(f"Popped item (smallest): {popped_item}")
print(f"Heap after first pop: {current_heap}")

popped_item_2 = heapq.heappop(current_heap)
print(f"Popped item (new smallest): {popped_item_2}")
print(f"Heap after second pop: {current_heap}")




# Max Heap
import heapq

initial_list = [5, 1, 9, 3, 7]

# 1. Negate all values
negated_list = [-x for x in initial_list]

# 2. Heapify the negated list
heapq.heapify(negated_list)

print(f"\n--- Heapify for Max Heap ---")
print(f"Initial list: {initial_list}")
print(f"Internal max heap state: {negated_list}")
print(f"Max element: {-negated_list[0]}") # 9



/*
How Min Heap Works with Paired Elements
When you insert paired elements (e.g., (priority, value) or [cost, node]) into a min heap, the heapq module compares them as follows:
    1. Primary Comparison: It compares the first element of each pair. The pair with the smallest first element is considered the "smaller" pair and is placed higher in the heap.
        Example: (1, 100) is smaller than (2, 50) because $1 < 2$.
    2. Tie-breaker (Secondary Comparison): If the first elements are equal, it compares the second element as a tie-breaker.        Example: (5, 20) is smaller than (5, 30) because $20 < 30$. 
*/

----------------------- HEAP For Pair elements ------------------
If you want the heap to be ordered by the second element of the paired integers, you need to use the same trick as the max heap, but apply it to your paired data structure before pushing it to the heap.
The heapq module always prioritizes the first element in the tuple/list.

1. Primary Method: Reorder the Pair
The simplest and most robust approach is to swap the elements in the pair so that the element you want to heapify on is listed first.
Let's assume your desired structure is $\text{(Data, Key)}$, but you want it ordered by Key. You push $\text{(Key, Data)}$ to the heap.

import heapq

# Data: (Name, Rating) - We want to prioritize the HIGHEST rating
data_with_ratings = [('Alice', 95), ('Bob', 80), ('Charlie', 95), ('Dana', 98)]

max_heap_by_rating = []

print("\n--- Max Heap on Second Element (Rating) ---")
for name, rating in data_with_ratings:
    # 1. Negate the Rating (the sort key)
    # 2. Push as (-Rating, Name)
    heapq.heappush(max_heap_by_rating, (-rating, name))

print("Popping in order of HIGHEST Rating:")
while max_heap_by_rating:
    neg_rating, name = heapq.heappop(max_heap_by_rating)
    actual_rating = -neg_rating
    
    print(f"Popped: Name={name}, Rating={actual_rating}")




Consider two heap elements:
E1: ((1, "Rishav"), "INDIA", (100, "Maths"))
E2: ((1, "Rishav"), "USA", (90, "Science"))

what if this is format is each elements in heap. On what basis of it will heapify ?

E1​ and E2​ are identical through the first two parts of A.They become different at B:
E1: "INDIA"
E2: "USA"
Since "INDIA" comes alphabetically before "USA", E1 is considered the smaller element and will sit higher in the min-heap.
The comparison proceeds element by element until a difference is found.