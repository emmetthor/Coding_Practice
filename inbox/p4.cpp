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
    
    const int dx[] = {0, 0, -1, 1}, dy[] = {-1, 1, 0, 0};
    const int MAX_V = 100;

    int r, c, e, t; cin >> r >> c >> e >> t;

    vector<string> mp(r);
    for (auto &s : mp) cin >> s;

    int xs = 0, ys = 0, xd = 0, yd = 0;
    for (int i = 0; i < r; i++) for (int j = 0; j < c; j++)
    {
        if (mp[i][j] == 'S')
        {
            xs = i; ys = j;
        }
        if (mp[i][j] == 'D')
        {
            xd = i, yd = j;
        }
    }

    queue<array<int, 5>> bfs;

    bool visi[MAX_V][MAX_V][MAX_V][11] = {};
    int dis[MAX_V][MAX_V][MAX_V][11] = {};
    for (int i = 0; i < MAX_V; i++) for (int j = 0; j < MAX_V; j++) for (int c = 0; c < MAX_V; c++) for (int k = 0; k < 11; k++) dis[i][j][c][k] = 1e9;

    dis[xs][ys][e][0] = 0;

    auto valid = [&](int x, int y, int curr_power) -> bool
    {
        return (x >= 0 && x < r && y >= 0 && y < c && mp[x][y] != 'X' && curr_power >= 0);
    };

    bfs.push({xs, ys, 0, dis[xs][ys][e][0], e});
    while (bfs.size())
    {
        auto [x, y, charge, len, curr_power] = bfs.front(); bfs.pop();
        cerr << "at " << x << ' ' << y << " | charge=" << charge << " | len=" << len << " | power=" << curr_power << '\n';

        if (visi[x][y][curr_power][charge]) continue;
        visi[x][y][curr_power][charge] = 1;
        for (int dir = 0; dir < 4; dir++)
        {
            int nx = x + dx[dir], ny = y + dy[dir];
            if (valid(nx, ny, curr_power - 1))
            {
                int ncharge = (mp[nx][ny] == 'E' ? charge + 1 : charge);
                int npower = (mp[nx][ny] == 'E' ? e : curr_power - 1);

                if (dis[nx][ny][npower][ncharge] > len + 1 && ncharge <= t)
                {
                    dis[nx][ny][npower][ncharge] = len + 1;
                    bfs.push({nx, ny, ncharge, len + 1, npower});
                }
            }
        }
    }

    int ans = 1e9;
    for (int i = 0; i < MAX_V; i++) for (int j = 0; j <= t; j++)
    {
        ans = min(ans, dis[xd][yd][i][j]);
    }

    cout << (ans == 1e9 ? -1 : ans);
}