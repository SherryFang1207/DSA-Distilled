# Trick: Unicode code points — ord() and chr()

## The concept
Every character in Unicode has a number: its **code point**, written
`U+XXXX` in hex. The codespace runs from **U+0000 to U+10FFFF**
(0 to 1,114,111 — about 1.1 million slots, organized into 17 planes
of 65,536). Familiar landmarks:

| Range | What lives there |
|---|---|
| U+0000–U+007F (0–127) | ASCII: control chars, digits, Latin letters, punctuation |
| U+0030–U+0039 (48–57) | digits '0'–'9' |
| U+0041–U+005A (65–90) | uppercase 'A'–'Z' |
| U+0061–U+007A (97–122) | lowercase 'a'–'z' |
| U+4E00–U+9FFF | common CJK characters |
| U+1F600 | 😀 (beyond the first plane — needs 4 bytes in UTF-8) |

Code point ≠ encoding. UTF-8/UTF-16/UTF-32 are byte representations of
code points (UTF-8 uses 1–4 bytes per character); the code point is the
abstract number. Python strings are sequences of code points, so
`len("😀") == 1` even though its UTF-8 encoding is 4 bytes. (One more
layer: what users see as one character, a grapheme cluster, can be
several code points — e.g. "é" can be U+00E9 alone or 'e' + combining
accent U+0301. Rarely matters in interviews; matters in real text code.)

## Converting both ways
```python
ord("a")        # 97      char -> code point
ord("😀")       # 128512
chr(97)         # "a"     code point -> char
chr(0x1F600)    # "😀"    hex works too
chr(ord("x"))   # "x"     round trip
```

## Why it matters for DSA: consecutive ranges are indexable
Digits and Latin letters occupy consecutive code points, so subtracting
the range start turns a character into a 0-based array index — no hash
map needed for counting:

```python
count = [0] * 26
for char in s:
    count[ord(char) - ord("a")] += 1   # 'a'->0 ... 'z'->25
key = tuple(count)   # lists are unhashable; tuples can be dict keys
```

## Variants
- Uppercase: `ord(char) - ord("A")`, or normalize with `char.lower()`.
- Digits: `ord(char) - ord("0")` gives 0..9; reverse with `chr(d + ord("0"))`.
- Case flip without .swapcase(): `'a' <= c <= 'z'` checks work because
  string comparison in Python is by code point.
- General ASCII: size-128 array indexed by `ord(char)` directly.
- Caesar-style shifts: `chr((ord(c) - ord("a") + shift) % 26 + ord("a"))`.

## Pitfalls
- Breaks silently on characters outside the assumed range (index error
  or, worse, a wrong-but-valid index). State the assumption out loud.
- `[0] * 26` is fine for ints; never build nested lists this way
  (`[[0]] * 26` shares one inner list).
- `ord()` takes exactly one character; `ord("ab")` raises TypeError.

## Seen in
- 49 Group Anagrams (count-tuple key)
- 242 Valid Anagram, 438/567 anagram windows (same counting idea)
