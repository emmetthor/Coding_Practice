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
#include <iterator>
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
    
    const int MAX_N = 1e5 + 5;
    const int MAX_L = 1e7 + 5;

    int l, w, n; cin >> l >> w >> n;

    vector<array<ll, 3>> inputs;
    ll side[MAX_N][2] = {};
    ll money[MAX_N] = {};
    ll pre_len[MAX_L] = {};
    ll pre_money[MAX_L] = {};

    side[0][0] = side[0][1] = 0;
    side[n + 1][0] = side[n + 1][1] = l;
    money[n + 1] = 1e18;
    for (int i = 1; i <= n; i++)
    {
        int b, e; ll c; cin >> b >> e >> c;
        inputs.push_back({b, e, c});
    }

    sort(inputs.begin(), inputs.end());

    for (int i = 1; i <= n; i++)
    {
        auto [b, e, c] = inputs[i - 1];
        side[i][0] = b;
        side[i][1] = e;
        money[i] = c;

        pre_len[i] += e - b;
        pre_money[i] += c;
    }

    for (int i = 0; i <= n; i++)
    {
        pre_len[i] += pre_len[i - 1];
        pre_money[i] += pre_money[i - 1];
    }

    ll ans = 1e18;
    for (int i = 0; i <= n; i++)
    {
        int start_pos = side[i][1];
        int low = i + 1, hi = n + 1;
        while (low <= hi)
        {
            int mid = (low + hi) / 2;

            int end_pos = side[mid][0];
            int all_len = end_pos - start_pos;

            ll move_len = pre_len[mid - 1] - pre_len[i];
            
            if (all_len - move_len >= w)
                hi = mid - 1;
            else
                low = mid + 1;
        }

        cerr << low << ' ' << hi << " | at: " << side[low][0] << ' ' << side[low][1] << '\n';

        ll move_money = pre_money[low - 1] - pre_money[i];
        ll all_len = side[low][0] - start_pos;
        ll move_len = pre_len[low - 1] - pre_len[i];

        cerr << all_len << ' ' << move_len << '\n';
        if (all_len - move_len < w) break;

        ans = min(ans, move_money);
        cerr << move_money << '\n';
    }

    cout << (ans == 1e18 ? -1 : ans);
}