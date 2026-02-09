#include <iostream>
#include <vector>
#include <string>
#include <cstdint>

using namespace std;

/*
Brute-force baseline (intentionally non-optimal):

For each start vertex i independently:
- Follow permutation edges until a node repeats.
- Extract the cycle from the first repeated node to the end of the walk prefix.
  (Since p is a permutation, every node lies on a directed cycle, so starting at i
   we will eventually return to i, and the walk is exactly its cycle repeated.)
- Count cursed nodes on that cycle.
- Compute answer using full cycles + remainder, and count remainder by indexing
  within the cycle (rotated to start at i).

This repeats cycle discovery for every i, leading to O(n^2) worst-case time.
*/

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t;
    cin >> t;
    while (t--) {
        int n;
        cin >> n;

        vector<int> p(n + 1);
        for (int i = 1; i <= n; i++) {
            cin >> p[i];
        }

        string s;
        cin >> s;

        vector<unsigned long long> l(n + 1);
        for (int i = 1; i <= n; i++) {
            cin >> l[i];
        }

        vector<unsigned long long> answer(n + 1, 0ULL);

        for (int i = 1; i <= n; i++) {
            unsigned long long li = l[i];
            if (li == 0ULL) {
                answer[i] = 0ULL;
                continue;
            }

            // Discover cycle by walking until a node repeats.
            vector<int> pos(n + 1, -1);
            vector<int> order;
            int cur = i;
            while (pos[cur] == -1) {
                pos[cur] = (int)order.size();
                order.push_back(cur);
                cur = p[cur];
            }

            int cycleStart = pos[cur];
            vector<int> cycle;
            cycle.reserve((size_t)order.size() - (size_t)cycleStart);
            for (int idx = cycleStart; idx < (int)order.size(); idx++) {
                cycle.push_back(order[idx]);
            }

            unsigned long long cycleLen = (unsigned long long)cycle.size();

            // Count cursed in the cycle.
            unsigned long long cursedInCycle = 0ULL;
            for (int v : cycle) {
                if (s[v - 1] == '0') {
                    cursedInCycle++;
                }
            }

            unsigned long long fullCycles = li / cycleLen;
            unsigned long long rem = li % cycleLen;

            // Find i's position inside the cycle (should always exist for permutations).
            int idxI = -1;
            for (int idx = 0; idx < (int)cycle.size(); idx++) {
                if (cycle[idx] == i) {
                    idxI = idx;
                    break;
                }
            }

            // Count cursed in the first 'rem' nodes of the cycle walk starting at i.
            unsigned long long cursedInRem = 0ULL;
            if (idxI != -1) {
                for (unsigned long long step = 0; step < rem; step++) {
                    int v = cycle[(size_t)((idxI + (int)step) % (int)cycleLen)];
                    if (s[v - 1] == '0') {
                        cursedInRem++;
                    }
                }
            } else {
                // Fallback (should not happen for valid permutation input).
                int v = i;
                for (unsigned long long step = 0; step < rem; step++) {
                    if (s[v - 1] == '0') {
                        cursedInRem++;
                    }
                    v = p[v];
                }
            }

            // Use __int128 for intermediate safety, then cast back.
            __int128 total = (__int128)fullCycles * (__int128)cursedInCycle + (__int128)cursedInRem;
            answer[i] = (unsigned long long)total;
        }

        for (int i = 1; i <= n; i++) {
            if (i > 1) cout << ' ';
            cout << answer[i];
        }
        cout << '\n';
    }

    return 0;
}