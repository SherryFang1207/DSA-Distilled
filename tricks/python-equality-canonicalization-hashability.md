# Python Equality, Canonicalization & Hashability

> DSA / Python Data Model notes — from Valid Anagram to Group Anagrams.

## 1. Value equality vs. object identity

Python's built-in containers implement value-based equality through `==`.

| Type | Equality semantics | Order matters? |
| --- | --- | --- |
| `list`, `tuple`, `str` | Corresponding elements are equal | Yes |
| `dict` | Same key-value pairs | No |
| `set`, `frozenset` | Same members | No |
| `Counter` | Same element counts (missing counts treated as zero in Python 3.10+) | No |

```python
[1, 2] == [2, 1]                         # False
{'a': 1, 'b': 2} == {'b': 2, 'a': 1}     # True
{1, 2} == {2, 1}                         # True
```

Built-in containers compare nested elements using their equality semantics, not merely their identities. This is not a universal deep-equality guarantee for arbitrary objects.

```python
a = {'x': [1, 2]}
b = {'x': [1, 2]}

a == b              # True
a is b              # False
a['x'] is b['x']    # False
```

- `==`: value equality, as defined by the type.
- `is`: object identity; use it for checks such as `x is None`.
- Unlike JavaScript's `===` on ordinary arrays and objects, Python container equality compares contents.

### Complexity

| Operation | Typical worst-case comparison cost* |
| --- | --- |
| `list` / `tuple` equality | O(n) |
| `dict` / `set` equality | O(n), assuming ordinary hash behavior |
| Identity (`is`) | O(1) |

\* Assuming constant-cost element comparisons and hashing. Nested objects and pathological hash collisions can increase the cost. Built-in does not mean O(1).

## 2. Custom objects: the equality protocol

Ordinary custom classes inherit identity-based equality unless they define or inherit another implementation of `__eq__`.

```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        if type(other) is not type(self):
            return NotImplemented
        return (self.x, self.y) == (other.x, other.y)

Point(1, 2) == Point(1, 2)  # True
```

`NotImplemented` lets Python try the other operand's equality implementation when appropriate. Tuple comparison is a concise way to compare selected fields.

### Dataclasses and named tuples

```python
from dataclasses import dataclass, field

@dataclass
class User:
    user_id: int
    name: str
    last_login: str = field(compare=False)

User(1, 'Alice', 'Monday') == User(1, 'Alice', 'Tuesday')  # True
```

`@dataclass` generates `__init__`, `__repr__`, and `__eq__` by default. Generated equality compares participating fields and requires identical types. `field(compare=False)` excludes a field from comparison. `NamedTuple` inherits tuple-style value equality.

### Comparing instance attributes

```python
vars(a) == vars(b)  # equivalent to a.__dict__ == b.__dict__ for ordinary instances
```

Useful for debugging and simple tests, but not a general equality contract: it may ignore class identity, properties, or slotted attributes, and include irrelevant caches or timestamps.

### External comparison rules

Sometimes equality depends on the context rather than the class itself:

```python
def same_user(a, b):
    return a.user_id == b.user_id

import math
math.isclose(0.1 + 0.2, 0.3)  # True
```

## 3. Representation vs. semantic equality

| Dunder method | Invocation | Responsibility |
| --- | --- | --- |
| `__str__` | `str(obj)`, `print(obj)` | Human-readable representation |
| `__repr__` | `repr(obj)` | Developer-readable representation |
| `__eq__` | `a == b` | Semantic equality |

Comparing `str(a) == str(b)` is valid only if the representation is guaranteed to encode exactly the intended equality semantics. Overriding `__str__` does not change `==`.

Avoid coupling presentation logic to equality: changing display formatting should not change whether two objects are considered equal.

For serialization-based comparison, define an explicit canonical representation:

```python
import json

def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':'))

canonical({'x': 1, 'y': 2}) == canonical({'y': 2, 'x': 1})  # True
```

Useful for snapshots, cache keys and cross-system comparison when the data model and serialization rules are explicitly agreed upon. This example normalizes JSON object key order; it is not a universal canonical JSON standard or a replacement for Python equality (e.g. `1 == 1.0`, but their JSON representations differ).

## 4. Canonicalization in DSA

Canonicalization converts equivalent inputs into a common representation. Ideally, two inputs have the same canonical key **if and only if** they are equivalent under the intended semantics.

| Equality semantics | Representation |
| --- | --- |
| Ignore order, preserve multiplicity | `sorted(arr)` or `Counter(arr)` |
| Ignore order and multiplicity | `set(arr)` |
| Case-insensitive text | `s.casefold()` |
| Fixed alphabet character frequency | `tuple(counts)` |
| Unordered unique members, hashable key | `frozenset(arr)` |

### LC 242 — Valid Anagram

```python
from collections import Counter

def is_anagram(s, t):
    return Counter(s) == Counter(t)
```

For lowercase English letters, use a fixed-size frequency difference array:

```python
def is_anagram(s, t):
    if len(s) != len(t):
        return False

    counts = [0] * 26
    base = ord('a')
    for c in s:
        counts[ord(c) - base] += 1
    for c in t:
        counts[ord(c) - base] -= 1

    return counts == [0] * 26
    # Alternatives: not any(counts), all(x == 0 for x in counts)
```

Time: O(n + m). Auxiliary space: O(1) for a fixed alphabet.

Character mapping reminders:

```python
ord('g') - ord('a')  # 6
chr(6 + ord('a'))    # 'g'
```

`ord` and `chr` operate on Unicode code points. Always use the same mapping base. Accidentally subtracting `ord('t')` instead of `ord('a')` can produce valid negative indices and silently access the wrong list elements.

### LC 49 — Group Anagrams

Rather than comparing every pair of words, group by a hashable canonical key.

```python
from collections import defaultdict

def group_anagrams(words):
    groups = defaultdict(list)
    for word in words:
        key = ''.join(sorted(word))
        groups[key].append(word)
    return list(groups.values())
```

Alternative for a fixed lowercase alphabet:

```python
def frequency_key(word):
    counts = [0] * 26
    for c in word:
        counts[ord(c) - ord('a')] += 1
    return tuple(counts)
```

For N words of maximum length K, sorting takes O(N K log K) time, while frequency-based grouping takes O(N(K + 26)) expected time, assuming ordinary hash behavior.

## 5. Equality and hashing

Hash-based containers (`dict`, `set`) require the following contract for hashable objects:

```text
a == b  =>  hash(a) == hash(b)
```

The converse is false: distinct values may have the same hash (hash collision). Hash values must remain stable during an object's lifetime, and equality-relevant state should not change while the object is used as a key.

Overriding `__eq__` without providing `__hash__` normally makes a class unhashable. This protects against inconsistent equality and hashing.

```python
@dataclass(frozen=True)
class Point:
    x: int
    y: int

len({Point(1, 2), Point(1, 2)})  # 1
```

A frozen dataclass with default equality generates a compatible hash, provided its participating fields are hashable. `frozen=True` does not recursively freeze nested objects.

| Object | Hashable? |
| --- | --- |
| `list`, `dict`, `set`, `Counter` | No |
| `str`, `int` | Yes |
| `tuple` | Only if all elements are hashable |
| `frozenset` | Yes |

Do not use `hash(obj)` alone as a substitute for equality. Use the actual canonical key in a dictionary or set so that collisions are resolved by equality checks.

## Interview cheat sheet

- Built-in container contents: `a == b`.
- Object identity: `a is b`.
- Custom value objects: `__eq__` or `@dataclass`.
- Selected fields: tuple comparison or an explicit comparator.
- Different representations of equivalent data: canonicalization.
- Frequency equality: `Counter`; hashable frequency key: `tuple(counts)`.
- Hash-based collections: preserve the equality/hash contract.
- Floating-point approximate equality: `math.isclose`.

## References

- [Python Data Model — object.__eq__ and object.__hash__](https://docs.python.org/3/reference/datamodel.html#object.__eq__)
- [Python Built-in Types — comparisons](https://docs.python.org/3/library/stdtypes.html#comparisons)
- [Dataclasses](https://docs.python.org/3/library/dataclasses.html)
- [Collections — Counter](https://docs.python.org/3/library/collections.html#collections.Counter)
