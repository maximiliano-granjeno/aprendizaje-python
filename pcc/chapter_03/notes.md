## Why is `motos.insert(99, 'bmw')` valid?

``` Python
>>> motos = ['honda', 'yamaha', 'btw', 'suzuki']

>>> motos.insert(99, 'bmw') # no error

>>> ['honda', 'yamaha', 'btw', 'suzuki', 'bmw']
```

Let's start with how slicing works.

Given `s = [0, 1, 2, 3, 4]:`

`s[1:4]` -> `[1, 2, 3]`   (it starts at index 1 and stops before index 4)

The slice `s[i:j]` is the sequence of items with index k such
that i <= k < j. In `s[1:4]`, k takes the values 1, 2 and 3; it stops at
k = 4 because 4 < 4 is false.

If i or j is greater than `len(s)`, Python uses `len(s)` instead

Now let's look at `.insert()`. Its syntax is `list.insert(index, value)`:

`s.insert(3, 10)` -> `[0, 1, 2, 10, 3, 4]`

This method is equivalent to `s[index:index] = [value]`. Note that `s[3:3]`
is an empty slice (no k satisfies 3 <= k < 3), the idea is that an empty 
slice can represent the gap between two adjacent elements.
so assigning to it fill the gap between 3 and 3 with the 10.
In other words it just inserts the new items at that position:

`s[3:3] = [10]` -> `[0, 1, 2, 10, 3, 4]`

Now consider `motos.insert(99, 'bmw')`. It's equivalent to
`motos[99:99] = ['bmw']`, so `i = j = 99`. Since both are greater than
len(motos), which is 4, Python uses 4 instead: `motos[4:4] = ['bmw']`,
an empty slice right after the last element.

In other words, `motos.insert(99, 'bmw')` is equivalent to
`motos.insert(4, 'bmw')`, which is the same as `motos.append('bmw')`.

## This also answers why `motos.insert(-1, 'ducati')` is also valid.
``` Python
>>> motos = ['honda', 'yamaha', 'suzuki']
>>> motos.insert(-1, 'ducati')
>>> ['honda', 'yamaha', 'ducati', 'suzuki']
```
If i or j is negative, the index is relative to the end of the sequence:
`len(s) + i` or `len(s) + j` is used instead. So:

`motos[-1:-1]` -> `motos[3-1:3-1]` -> `motos[2:2]`

which is the gap between 'yamaha' and 'suzuki'. Note that `insert(-1, x)`
does NOT append: it inserts before the last element. And if `len(s) + i`
is still negative (e.g. `insert(-99, x)`), Python uses 0, so x goes at the
beginning.
