# Arrays/Strings & Hashing — question list

Curated 2026-12-10. Crash-course chapters (arrays/strings, hashing) already
completed, so easies from the course are excluded; this list is the
interview-frequency layer on top. Tiers: foundation = must be able to write
cold, advanced = frequent Medium/Hard variants, misc = catch-all (deprioritized).
★ = Dec 10 core set.

## Foundation
- [ ] 1 Two Sum (Easy) — complement lookup; the hash-map template
- [ ] 242 Valid Anagram (Easy) — frequency counting
- [x] ★ 49 Group Anagrams (Medium) — canonical key design (sorted / count tuple)
- [x] ★ 238 Product of Array Except Self (Medium) — prefix/suffix, no division
- [ ] 125 Valid Palindrome (Easy) — converging pointers + filtering
- [ ] ★ 167 Two Sum II (Medium) — sorted two pointers, O(1) space
- [ ] 121 Best Time to Buy and Sell Stock (Easy) — one-pass min tracking
- [ ] ★ 3 Longest Substring Without Repeating Characters (Medium) — variable window + last-seen map (redo timed)

## Advanced
- [ ] ★ 15 3Sum (Medium) — sort + two pointers + dedup discipline
- [ ] 11 Container With Most Water (Medium) — converging pointers, greedy move
- [ ] ★ 347 Top K Frequent Elements (Medium) — bucket sort vs heap trade-off
- [ ] 128 Longest Consecutive Sequence (Medium) — set + sequence-start check, O(n)
- [ ] 560 Subarray Sum Equals K (Medium) — prefix sum + hash map counting
- [ ] 424 Longest Repeating Character Replacement (Medium) — window validity via max frequency
- [ ] 567 Permutation in String (Medium) — fixed window frequency match (alt: 438)
- [ ] 36 Valid Sudoku (Medium) — multi-constraint hash tracking
- [ ] 271 Encode and Decode Strings (Medium, Premium) — serialization design
- [ ] 76 Minimum Window Substring (Hard) — window + need/have counts
- [ ] 42 Trapping Rain Water (Hard) — two pointers with left/right max
- [ ] 239 Sliding Window Maximum (Hard) — monotonic deque

## Misc
- [x] 2295 Replace Elements in an Array (Medium, daily 2026-12-10) — value->index map
