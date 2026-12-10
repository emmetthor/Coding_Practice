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

const int MAX_N = 1e5 + 5;

ll n, l;
ll p[MAX_N] = {};
ll last_high[MAX_N] = {};

ll need_money(ll r)
{
    ll result = 0;
    for (int i = 1; i <= n; i++)
    {
        result += 1ll * min(i - last_high[i] - 1, r) * p[i];
        //cerr << "p[" << i << "] gave " << min(i - last_high[i] - 1, r) << " people new high\n";
    }
    return result;
}

int main() {
    cin.tie(0) -> sync_with_stdio(0);
    
    cin >> n >> l;

    for (int i = 1; i <= n; i++) cin >> p[i];

    // get last high
    vector<ll> stk;
    for (int i = n; i >= 0; i--)
    {
        while (stk.size() && p[stk.back()] <= p[i])
        {
            last_high[stk.back()] = i;
            stk.pop_back();
        }

        stk.push_back(i);
    }

    for (int i = 1; i <= n; i++) cerr << last_high[i] << ' '; cerr << '\n';

    // binary search
    ll low = 0, hi = n - 1;
    while (low <= hi)
    {
        ll mid = (low + hi) / 2;

        if (need_money(mid) > l)
            hi = mid - 1;
        else 
            low = mid + 1;
    }

    cerr << low << ' ' << need_money(low) << '\n';

    cout << low - 1;
}