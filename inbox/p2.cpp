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
#include <pthread.h>
using namespace std;

#ifdef LOCAL
    bool debug_mode = 1;
#else
    bool debug_mode = 0;
#endif

using ll = long long;
#define cerr if(debug_mode) cerr

struct DSU
{
    int n;
    vector<int> p, s;

    DSU (int _n) : n(_n), p(_n), s(_n)
    {
        for (int i = 0; i < n; i++)
        {
            p[i] = i;
            s[i] = 1;
        }
    }

    int leader(int x)
    {
        return (p[x] == x ? x : p[x] = leader(p[x]));
    }

    bool merge(int a, int b)
    {
        a = leader(a); b = leader(b);

        if (a == b) return 0;

        if (s[a] < s[b]) swap(a, b);
        s[a] += s[b];
        p[b] = a;

        return 1;
    }
};

int main() {
    cin.tie(0) -> sync_with_stdio(0);
    
    int n, m, s, t, x; cin >> n >> m >> s >> t >> x;

    vector<array<ll, 4>> edge;
    for (int i = 1; i <= m; i++)
    {
        int u, v; ll w; cin >> u >> v >> w;
        edge.push_back({w, u, v, i});
    }

    sort(edge.begin(), edge.end());

    DSU dsu(n + 1);
    ll mst = 0;
    vector<bool> choose(m + 1);
    for (auto [w, u, v, i] : edge)
    {
        if (dsu.merge(u, v))
        {
            choose[i] = 1;
            mst += w;
        }
    }

    // check all connect
    set<int> leaders;
    for (int i = 1; i <= n; i++)
    {
        leaders.insert(dsu.leader(i));
    }
    if (leaders.size() != 1)
    {
        cout << -1;
        return 0;
    }

    DSU broke(n + 1);

    for (auto [w, u, v, i] : edge)
    {
        if (choose[i])
        {
            if (i == x) continue; // broke
            broke.merge(u, v);
        }
    }

    bool valid = 0;

    // check need extra or not
    if (broke.leader(s) == broke.leader(t))
    {
        cout << mst;
        return 0;
    }

    for (auto [w, u, v, i] : edge)
    {
        if (choose[i] || i == x) continue; // used

        if (broke.merge(u, v))
        {
            valid = 1;
            mst += w;
        }
    }

    cout << (valid ? mst : -1);
}