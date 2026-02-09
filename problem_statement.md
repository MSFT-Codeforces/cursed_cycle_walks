**Cursed Cycle Walks**

Time Limit: **1 seconds**

Memory Limit: **128 MB**

You are given a permutation $p$ of $\{1,2,\dots,n\}$ and a binary string $s$ of length $n$:

- $p_i$ denotes the next vertex visited from vertex $i$.
- $s_i='0'$ means vertex $i$ is **cursed**, and $s_i='1'$ means it is **safe**.

You are also given an array $L$ where $L_i$ is a non-negative integer.

Starting from vertex $i$, consider the infinite walk:
$$
i,\ p_i,\ p_{p_i},\ p_{p_{p_i}},\dots
$$

Let $G(i)$ be the number of cursed vertices among the first $L_i$ visited vertices of this walk (the starting vertex counts as the first). If $L_i=0$, then $G(i)=0$.

For each test case, output $G(1),G(2),\dots,G(n)$.

**Input Format:-**

The first line contains an integer $t$ — the number of test cases.

For each test case:
1. One integer $n$.
2. $n$ integers $p_1,p_2,\dots,p_n$ — a permutation of $\{1,2,\dots,n\}$.
3. A string $s$ of length $n$ consisting only of characters `'0'` and `'1'`.
4. $n$ integers $L_1,L_2,\dots,L_n$.

**Output Format:-**

For each test case, print $n$ integers:
$$
G(1)\ G(2)\ \dots\ G(n)
$$
in one line.

**Constraints:-**

- $1 \le t \le 2 \cdot 10^5$
- $1 \le n \le 2 \cdot 10^5$
- $p$ is a permutation of $\{1,\dots,n\}$
- $s$ consists of `'0'` and `'1'$
- $0 \le L_i \le 10^{18}$
- $\sum n \le 2 \cdot 10^5$ over all test cases
**Examples:-**
 - **Input:**
```
5
1
1
0
0
2
2 1
10
2 0
3
1 2 3
101
1 2 3
4
2 3 4 1
0011
3 4 5 6
2
1 2
11
1000000000000000000 1
```

 - **Output:**
```
0
1 0
0 2 0
2 2 2 3
0 0
```

 - **Input:**
```
1
12
2 3 4 5 6 7 8 9 10 11 12 1
010101010101
11 12 13 23 24 25 0 1 2 36 37 1000000000000000000
```

 - **Output:**
```
6 6 7 11 12 12 0 0 1 18 19 500000000000000000
```

**Note:-**
In the first example, test case 1 has $n=1$, $p_1=1$, $s="0"$, and $L_1=0$, so by definition $G(1)=0$ (when $L_i=0$ we count no vertices).

In the first example, test case 2 forms a 2-cycle $1 \to 2 \to 1$ with $s="10"$ (only vertex $2$ is cursed). For $i=1$, the first $L_1=2$ visited vertices are $(1,2)$ so $G(1)=1$; for $i=2$, $L_2=0$ so $G(2)=0$.

In the first example, test case 3 has three self-loops ($p_i=i$). Vertex $2$ is the only cursed one since $s="101"$. Thus, from $i=2$ the walk is $(2,2,2,\dots)$ and among the first $L_2=2$ vertices all are cursed, so $G(2)=2$, while $G(1)=0$ and $G(3)=0$.

In the first example, test case 4 is a 4-cycle $1 \to 2 \to 3 \to 4 \to 1$ with $s="0011"$ (vertices $1,2$ are cursed). For instance, from $i=4$ and $L_4=6$, the first 6 visited vertices are $(4,1,2,3,4,1)$, which contain 3 cursed vertices $(1,2,1)$, so $G(4)=3$ (and similarly for the other starts).

In the first example, test case 5 has $p_1=1$, $p_2=2$ and $s="11"$ so all vertices are safe; therefore every $G(i)=0$ for any $L_i$ (including $L_1=10^{18}$).

In the first example, the second sample input has one 12-cycle $1 \to 2 \to \cdots \to 12 \to 1$ and $s="010101010101"$, so each full cycle of length 12 contains exactly 6 cursed vertices. Hence for each $i$,
$$
G(i)=\left\lfloor \frac{L_i}{12} \right\rfloor \cdot 6 \;+\; \text{(cursed count in the first } (L_i \bmod 12)\text{ steps starting from } i).
$$
For example, for $i=3$, $L_3=13$ gives one full cycle (6 cursed) plus 1 more visited vertex (vertex 3 is cursed), so $G(3)=7$; and for $i=12$, $L_{12}=10^{18}$ gives $\left\lfloor 10^{18}/12 \right\rfloor \cdot 6=499999999999999998$ plus the first 4 vertices from 12, namely $(12,1,2,3)$ which contain 2 cursed vertices, totaling $500000000000000000$.