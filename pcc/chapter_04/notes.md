# Exercise A
Exercise A consists of lab exercises from Chapter 4 (lists and loops) that I couldn't explain.
Here is a short list of them: 
- L1 · the for loop under the hood
- L2 · the for loop variable after the loop
- L3 · reassigning the for loop variable
- L4 · deleting while iterating
- L5 · range is not a list
- L6 · adding floats
- L7 · slices vs. out-of-range indexes
- L8 · identity vs. equality
- L9 · shallow copy
- L10 · the tic-tac-toe board
- L11 · is this a tuple?
- L12 · the tuple puzzle

### L3 · Reassigning a loop variable

When I run:

```python
nums = [1, 2, 3]
for n in nums:
    n = n * 10

print(nums)  # [1, 2, 3]
```

one might expect `[10, 20, 30]`, but `nums` doesn't change. The `for` loop assigns each element of `nums` to the name `n` (`n = nums[0]`, then `n = nums[1]`, …). Then `n = n * 10` creates a new integer object and rebinds `n` to it. The list's slots still refer to the original values, so `nums` is never mutated.

This doesn't depend on whether the elements are mutable: assigning to a name never modifies the object that name referred to before. Mutability only decides whether a value *can* be changed in place (like a `list` with `.append()`), or whether every "change" produces a new object (`int`, `float`, `str`, `tuple`).

Ned Batchelder calls this distinction "rebinding the name vs. mutating the value": `x = x + 1` makes `x` refer to a new value, while `nums.append(4)` modifies the value `nums` already refers to.

To actually change the list, assign to its slots or build a new list:

```python
# mutate in place
for i, n in enumerate(nums):
    nums[i] = n * 10

# or build a new list and rebind nums
nums = [n * 10 for n in nums]
```

https://nedbatchelder.com/text/names.html

### L5 · `range` is not a list

No. In Python 3, `range` is its own immutable sequence type. To see the difference, compare how much memory each one takes for a large argument:

```python
>>> import sys
>>> sys.getsizeof(range(1_000_000)), sys.getsizeof(list(range(1_000_000)))
(48, 8000056)
```

A `range` object only stores its `start`, `stop` and `step` values, so it always takes the same small amount of memory, no matter how many numbers it represents. Each item is computed only when it's needed.

The list, on the other hand, stores one 8-byte reference per item: 1,000,000 × 8 = 8,000,000 bytes.

https://docs.python.org/3/library/stdtypes.html#range

### L10 · the tic-tac-toe board

I thought `board = [['.'] * 3] * 3` was a simple way to create a 3x3 matrix. It turns out it isn't. But why? Let's dig into what it actually does:

1. `row = ['.'] * 3` creates a list whose three slots all hold the same reference to the string `'.'`. Assigning to one slot (`row[0] = 'X'`) only changes where that slot points; the other two still point to `'.'`. Sharing `'.'` is harmless because strings are immutable: nobody can change that object, only replace it.
2. The outer part basically does `board = [row] * 3`. The inner list is created only once, so this gives a list of size 3 where every slot refers to the same list object. To prove it, try `board[0] is board[1]`: it returns `True`.
3. Because that shared object is a mutable list, `board[0][0] = 'X'` mutates the one list that every slot refers to, so the change shows up in every row:
   `[['X', '.', '.'], ['X', '.', '.'], ['X', '.', '.']]`

**Rule:** `a[i] = x` modifies the list `a`. Anything else pointing to `a` sees the change too.

**Fix:** `board = [['.'] * 3 for _ in range(3)]` evaluates `['.'] * 3` on every iteration, creating three separate lists.

https://docs.python.org/3/faq/programming.html#how-do-i-create-a-multidimensional-list


# Exercise B
 
### Why numbering should start at zero

To denote a subsequence such as 2, 3, …, 12, Dijkstra compares four conventions and prefers $2 \le i < 13$: inclusive lower bound, exclusive upper bound. With this convention:

- the difference between the bounds equals the length of the subsequence (13 − 2 = 11 elements);
- two adjacent subsequences share a bound: $2 \le i < 7$ and $7 \le i < 13$;
- a subsequence that starts at 0 doesn't need an "unnatural" bound like $-1 < i$;
- the empty sequence is written cleanly as $2 \le i < 2$, instead of $2 \le i \le 1$.

Given this convention, a sequence of N elements whose first element has index 1 is written $1 \le i < N+1$, whereas starting at 0 gives the cleaner $0 \le i < N$. In other words, an element's index equals the number of elements that come before it.

This is exactly how `range(0, N)` and slicing (`a[2:13]`) work in Python.

https://www.cs.utexas.edu/~EWD/transcriptions/EWD08xx/EWD831.html

# Exercise C
 
### Why each moving average is labeled with the date of its last observation, not its first

A trailing moving average over k days computed at date t only uses observations t−k+1, …, t, so its value is already known at t. If it were labeled with its first date, the value at t would include k−1 future observations: a feature built that way leaks information that wouldn't be available at prediction time (look-ahead bias, a form of data leakage).

That's also what keeps a chronological train/test split clean: no row in the training set contains data from the test period.


# Ruff version

```bash
uvx ruff --version
ruff 0.17.6
```
