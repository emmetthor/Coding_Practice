/*
Date: 2026-12-05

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

ll f(ll n)
{
    string sn = to_string(n);
    ll res = 0;
    for (auto c : sn)
    {
        res += (c - '0') * (c - '0');
    }

    return res;
}

int main() {
    cin.tie(0) -> sync_with_stdio(0);
    
    ll x; cin >> x;

    int steps = 0;
    set<ll> repeats;
    while (1)
    {
        if (repeats.insert(x).second == false)
        {
            cout << x; return 0;
        }
        if (x == 1)
        {
            cout << steps; return 0;
        }

        x = f(x);
        steps++;
    }
}