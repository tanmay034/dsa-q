# CodeChef Problem

> **Platform:** `CodeChef` | **Topic:** `Arrays` | **Languages:** `JAVA, CPP, PYTHON` | [Problem Link](https://www.codechef.com/practice/course/arrays-new/ARRAYSP01/problems/CS2023_STK)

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

- **Time Complexity:** `O(N²) — Nested loop traversal`
- **Space Complexity:** `O(1) — Constant auxiliary space (in-place)`

---

## Solution

### JAVA (`optimal.java`)

```java
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        int t = scanner.nextInt();

        while (t-- > 0) {
            int n = scanner.nextInt();
            int[] a = new int[n];
            int[] b = new int[n];

            for (int i = 0; i < n; i++) {
                a[i] = scanner.nextInt();
            }

            for (int i = 0; i < n; i++) {
                b[i] = scanner.nextInt();
            }
        }
        // Your code goes here
    }
}
```

### CPP (`optimal.cpp`)

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    int t;
    cin>>t;
    while(t--){
        int n;
        cin>>n;
        int a[n],b[n];
        for(int i=0;i<n;i++){
            cin>>a[i];
        }
        for(int i=0;i<n;i++){
            cin>>b[i];class Solution {
public:
//for storing already solved problems
    unordered_map<string,bool> mp;
    
    
    bool isScramble(string s1, string s2) {
        //base cases
        
        int n = s1.size();
        
        //if both string are not equal in size
        if(s2.size()!=n)
            return false;
        
        //if both string are equal
        if(s1==s2)
         return true;   
        
            
        
        //if code is reached to this condition then following this are sure:
        //1. size of both string is equal
        //2.  string are not equal
        //so size is equal (where size==1) and they are not equal then obviously false
        //example 'a' and 'b' size is equal ,string are not equal
        if(n==1)
            return false;
        
        string key = s1+" "+s2;
        
		//check if this problem has already been solved
        if(mp.find(key)!=mp.end())
            return mp[key];
        
        //for every iteration it can two condition 
        //1.we should proceed without swapping
        //2.we should swap before looking next
        for(int i=1;i<n;i++)
        {

            //ex of without swap: gr|eat and rg|eat
            bool withoutswap = (
                //left part of first and second string
                isScramble(s1.substr(0,i),s2.substr(0,i)) 
                
                &&
                
                //right part of first and second string;
                isScramble(s1.substr(i),s2.substr(i))
                );
            
            
            
            //if without swap give us right answer then we do not need 
            //to call the recursion withswap
            if(withoutswap)
                return true;
            
            //ex of withswap: gr|eat  rge|at
			//here we compare "gr" with "at" and "eat" with "rge"
            bool withswap = (
                //left part of first and right part of second 
                isScramble(s1.substr(0,i),s2.substr(n-i)) 
                
                &&
                
                //right part of first and left part of second
                isScramble(s1.substr(i),s2.substr(0,n-i)) 
                );
            
            
            
            //if withswap give us right answer then we return true
            //otherwise the for loop do it work
            if(withswap)
                return true;
            //we are not returning false in else case 
            //because we want to check further cases with the for loop
        }
        
        
        return mp[key] = false;
        
    }
};
        }
    }
	// your code goes here

}
```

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