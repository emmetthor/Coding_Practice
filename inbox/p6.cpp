/*
Date: 2026-11-15

Tags:
Independent:
Understanding:
Implementation:
Recognition:

Mistakes:
*/
#include <bits/stdc++.h>
using namespace std;

#ifdef LOCAL
    bool debug_mode = 1;
#else
    bool debug_mode = 0;
#endif

using ll = long long;
#define cerr if(debug_mode) cerr

int main() {
    cin.tie(0) -> sync_with_stdio(0);
    
    int n, s, t; cin >> n >> s >> t;
    vector<int> d(s);
    for (auto &i : d) cin >> i;

    string ss; cin >> ss;
    
    vector<vector<int>> a(n, vector<int>(2));
    int id1 = 0, id2 = 1;

    for (int i = 0; i < n; i++) a[i][id1] = ss[i] - '0';

    for (int i = 0; i < t; i++)
    {
        for (int j = 0; j < n; j++)
        {
            a[j][id2] = 0;
            for (int k = 0; k < s; k++)
            {
                a[j][id2] ^= a[(j + d[k]) % n][id1];
            }
        }
        swap(id1, id2);
    }

    for (int i = 0; i < n; i++) cout << a[i][id1];
}