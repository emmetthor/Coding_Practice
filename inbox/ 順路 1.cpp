/*
Date: 2026-11-27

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
    
    int n; cin >> n;
    vector<vector<int>> e(n + 1);
    for (int i = 2; i <= n; i++)
    {
        int p; cin >> p;
        e[i].push_back(p);
        e[p].push_back(i);
    }

    vector<int> in(n + 1), out(n + 1);
    int timer = 0;
    
    auto dfs = [&](auto self, int x, int p) -> void
    {
        timer++;
        in[x] = timer;

        for (auto y : e[x])
        {
            if (y == p) continue;
            self(self, y, x);
        }

        out[x] = timer;
    };

    dfs(dfs, 1, 1);

    int q; cin >> q;
    while (q--)
    {
        int x, y; cin >> x >> y;
        if (in[x] <= in[y] && in[y] <= out[x])
        {
            cout << 1 << '\n';
        } else cout << 0 << '\n';
    }
}