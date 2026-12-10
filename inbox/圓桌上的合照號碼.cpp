/*
Date: 2026-12-02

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
    vector<ll> s(n); for (auto &i : s) cin >> i;

    vector<ll> b(n);
    for (int i = 1; i < n; i++)
    {
        b[i] = s[i - 1] - b[i - 1];
    }

    ll min_odd = 1e18, min_even = 1e18;
    for (int i = 0; i < n; i++)
    {
        if (i % 2 == 0)
        {
            min_odd = min(min_odd, b[i]);
        }
        else
        {
            min_even = min(min_even, b[i]);
        }
    }

    auto build = [&](ll x) -> vector<ll>
    {
        vector<ll> res(n);
        for (int i = 0; i < n; i++)
        {
            res[i] = b[i] + (i % 2 == 0 ? x : -x);
        }

        return res;
    };

    vector<ll> test1 = build(1 - min_odd), test2 = build(min_even - 1);

    auto test = [&](vector<ll> &vec) -> bool
    {
        bool valid = 1;

        vector<int> cnt(n + 1);
        for (int i = 0; i < n; i++)
        {
            if (1 <= vec[i] && vec[i] <= n)
                cnt[vec[i]]++;
            else valid = 0;
        }
        
        for (int i = 1; i <= n; i++) if (cnt[i] == 0) valid = 0;

        if (vec[0] + vec[n - 1] != s[n - 1]) valid = 0;

        return valid;
    };

    bool res1 = test(test1), res2 = test(test2);
    int valid_cnt = res1 + res2;
    cout << valid_cnt << '\n';

    auto print = [&](vector<ll> &vec) -> void { for (int i = 0; i < n; i++) cout << vec[i] << " \n"[i == n - 1]; };

    if (valid_cnt == 0) return 0;
    if (res1 && res2) print(test1 < test2 ? test1 : test2);
    else print(res1 ? test1 : test2);
}