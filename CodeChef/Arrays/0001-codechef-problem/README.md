# CodeChef Problem

> **Platform:** `CodeChef` | **Topic:** `Arrays` | **Languages:** `PYTHON` | [Problem Link](https://www.codechef.com/practice/course/arrays-new/ARRAYSP01/problems/CS2023_STK)

---

## Problem Statement

### CodeChef Streak
CodeChef offers a feature called *streak count*. A streak is maintained if you solve **at least one** problem daily.

Om and Addy actively maintain their streaks on CodeChef. Over a span of NNN consecutive days, you have observed the count of problems solved by each of them.

Your task is to determine the **maximum** streak achieved by Om and Addy and find who had the longer maximum streak.

### Input Format

* The first line of input will contain a single integer TTT, denoting the number of test cases.

Each test case consists of multiple lines of input.

* The first line of each test case contains an integer NNN — the number of days.

* The second line of each test case contains NNN space-separated integers, the ithi^{th}ith of which is AiA_iAi​, representing the problems solved by Om on the ithi^{th}ith day.

* The third line of each test case contains NNN space-separated integers, the ithi^{th}ith of which is BiB_iBi​, representing the problems solved by Addy on the ithi^{th}ith day.

### Output Format

For each test case, output:

* `OM`, if Om has longer maximum streak than Addy;

* `ADDY`, if Addy has longer maximum streak than Om;

* `DRAW`, if both have equal maximum streak.

You may print each character in uppercase or lowercase. For example, `OM`, `om`, `Om`, and `oM`, are all considered the same.

### Constraints

* 1≤T≤1051 \leq T \leq 10^{5}1≤T≤105

* 1≤N≤1051 \leq N \leq 10^{5}1≤N≤105

* 0≤Ai,Bi≤1090 \leq A_i, B_i \leq 10^{9}0≤Ai​,Bi​≤109

* The sum of NNN over all test cases won't exceed 6⋅1056\cdot 10^{5}6⋅105.

### Sample 1:

Input**

Output**

```
3
6
1 7 3 0 2 13
0 2 3 4 5 0
3
1 3 4
3 1 2
5
1 2 3 0 1
1 2 0 2 3
```

```
Addy
Draw
Om
```

### Explanation:

**Test case 111:** Om has a maximum streak of 333 days, while Addy has a maximum streak of 444 days.

**Test case 222:** Both have the same maximum streak of 333 days.

**Test case 333:** Addy has a maximum streak of 222 days and Om has a maximum streak of 333 days.

---

## Complexity Analysis

- **Time Complexity:** `O(N) — Linear scan through the input`
- **Space Complexity:** `O(N) — Auxiliary data structure storage`

---

## Solution

### PYTHON (`optimal.py`)

```python
t = int(input())

while t > 0:
    n = int(input())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
    t -= 1
# Your code goes here
```

---

*Synced automatically with [DSASync](https://github.com/tanmay-devx/DSASync).*