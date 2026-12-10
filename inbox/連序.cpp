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

int main() {
    cin.tie(0) -> sync_with_stdio(0);
    
    int n; cin >> n;
    vector<ll> a(n); for (auto &i : a) cin >> i;

    vector<pair<int, int>> tmp;
    for (int i = 0; i < n; i++)
    {
        int lst = 0;
        int ma = 0;
        bool recording = 0;
        for (int j = 0; j < 40; j++)
        {
            if (((a[i] >> j) & 1) == 0 && recording == 1)
            {
                recording = 0;
                ma = max(ma, j - lst);
            }

            if (((a[i] >> j) & 1) == 1 && recording == 0)
            {
                recording = 1;
                lst = j;
            }
        }
        if(recording == 1) ma = max(ma, n - lst);

        tmp.push_back({ma, a[i]});
    }

    sort(tmp.begin(), tmp.end());

    for (int i = 0; i < n; i++) cout << tmp[i].second << " \n"[i == n - 1];
}