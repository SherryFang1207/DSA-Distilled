# Trick: letter counting with ord()

`ord(char)` returns a character's Unicode code point. For lowercase
English letters the code points are consecutive, so subtracting the
first letter's code point turns a letter into a 0-based index:

```python
ord("a") - ord("a")  # 0
ord("c") - ord("a")  # 2
ord("z") - ord("a")  # 25
```

That makes a fixed-size count array possible — no hash map needed:

```python
count = [0] * 26
for char in s:
    count[ord(char) - ord("a")] += 1
key = tuple(count)   # lists are unhashable; tuples can be dict keys
```

## When to use it
- Alphabet is small and known (lowercase a-z, digits, ASCII).
- You need a frequency signature as a dict key or for comparison.

## Variants
- Uppercase: `ord(char) - ord("A")`, or normalize with `char.lower()`.
- Digits: `ord(char) - ord("0")` gives 0..9.
- General ASCII: size 128 array indexed by `ord(char)` directly.

## Pitfalls
- Breaks silently on characters outside the assumed range (index error
  or, worse, a wrong-but-valid index). State the assumption out loud.
- `[0] * 26` is fine for ints; never build nested lists this way
  (`[[0]] * 26` shares one inner list).

## Seen in
- 49 Group Anagrams (count-tuple key)
- 242 Valid Anagram, 438/567 anagram windows (same counting idea)
