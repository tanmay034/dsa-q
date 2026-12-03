# 1 to n Without Loop

> **Platform:** `GFG` | **Topic:** `Recursion-Backtracking` | **Languages:** `CPP` | [Problem Link](https://www.geeksforgeeks.org/problems/print-1-to-n-without-using-loops3621/1)

---

## Problem Statement

Given an positive integer n, print numbers from 1 to n without using loops. 

Implement the function `**printTillN()**` to print the numbers from 1 to n as space-separated integers.

**Examples 
**

```
Input: n = 5
Output: 1 2 3 4 5
Explanation: We have to print numbers from 1 to 5.
```

```
Input: n = 10
Output: 1 2 3 4 5 6 7 8 9 10
Explanation: We have to print numbers from 1 to 10.
```

---

## Complexity Analysis

- **Time Complexity:** `O(N²) — Nested loop traversal`
- **Space Complexity:** `O(N) — Auxiliary data structure storage`

---

## Solution

### CPP (`optimal.cpp`)

```cpp
void printTillN(int n) {
    // code here
    
}
class Solution {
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
};class Solution {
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
```

---

*Synced automatically with [DSASync](https://github.com/tanmay-devx/DSASync).*