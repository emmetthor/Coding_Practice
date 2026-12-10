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
    
    int cube[10][13] = {};

    auto fill_square = [&](int x, int y, int c) -> void
    {
        for (int i = x; i <= x + 2; i++) for (int j = y; j <= y + 2; j++) cube[i][j] = c;
    };
    fill_square(1, 4, 1);
    fill_square(4, 1, 2);
    fill_square(4, 4, 3);
    fill_square(4, 7, 4);
    fill_square(4, 10, 5);
    fill_square(7, 4, 6);

    auto print = [&]() -> void
    {
        for (int i = 1; i <= 9; i++) for (int j = 1; j <= 12; j++) cerr << cube[i][j] << " \n"[j == 12];
        cerr << '\n';
    };

    print();

    auto turn_square = [&](int x, int y, int dir) -> void
    {
        int new_cube[10][13] = {};
        for (int i = 1; i <= 9; i++) for (int j = 1; j <= 12; j++) new_cube[i][j] = cube[i][j];

        for (int i = 0; i < 3; i++)
        {
            for (int j = 0; j < 3; j++)
            {
                if (dir == 1)
                    new_cube[x + j][y + 2 - i] = cube[x + i][y + j];
                else if (dir == -1)
                    new_cube[x + 2 - j][y + i] = cube[x + i][y + j];
            }
        }

        for (int i = 1; i <= 9; i++) for (int j = 1; j <= 12; j++) cube[i][j] = new_cube[i][j];
    };

    auto horizontal = [&](int dir, int layer) -> void
    {
        int new_layer[13] = {};
        for (int i = 1; i <= 12; i++)
        {
            new_layer[(i + dir * 3 - 1 + 12) % 12 + 1] = cube[layer][i];
        }
        for (int i = 1; i <= 12; i++)
        {
            cube[layer][i] = new_layer[i];
        }

        if (layer == 4) turn_square(1, 4, -dir);
        if (layer == 6) turn_square(7, 4, dir);
    };

    auto vertical = [&](int dir, int layer) -> void
    {
        int new_cube[10][13] = {};
        auto move_line = [&](int x1, int y1, int x2, int y2) -> void
        {
            for (int i = 0; i < 3; i++)
            {
                new_cube[x2 + i][y2] = cube[x1 + i][y1];
            }
        };
        auto move_line_reverse = [&](int x1, int y1, int x2, int y2) -> void
        {
            for (int i = 0; i < 3; i++)
            {
                new_cube[x2 + (2 - i)][y2] = cube[x1 + i][y1];
            }
        };

        for (int i = 1; i <= 9; i++) for (int j = 1; j <= 12; j++) new_cube[i][j] = cube[i][j];

        if (dir == 1)
        {
            move_line(1, layer, 4, layer);
            move_line(4, layer, 7, layer);
            move_line_reverse(7, layer, 4, 12 - (layer - 4));
            move_line_reverse(4, 12 - (layer - 4), 1, layer);
        }
        else if (dir == -1)
        {
            move_line(4, layer, 1, layer);
            move_line(7, layer, 4, layer);
            move_line_reverse(4, 12 - (layer - 4), 7, layer);
            move_line_reverse(1, layer, 4, 12 - (layer - 4));
        }

        for (int i = 1; i <= 9; i++) for (int j = 1; j <= 12; j++) cube[i][j] = new_cube[i][j];

        if (layer == 4) turn_square(4, 1, dir);
        if (layer == 6) turn_square(4, 7, -dir);
    };

    auto turn = [&](int dir) -> void
    {
        int new_cube[10][13] = {};
        auto move_square = [&](int x1, int y1, int x2, int y2) -> void
        {
            for (int i = 0; i < 3; i++)
            {
                for (int j = 0; j < 3; j++)
                {
                    new_cube[x2 + i][y2 + j] = cube[x1 + i][y1 + j];
                }
            }
        };

        if (dir == 1)
        {
            for (int i = 1; i <= 9; i++) for (int j = 1; j <= 12; j++) new_cube[i][j] = cube[i][j];
            move_square(1, 4, 4, 7);
            move_square(4, 7, 7, 4);
            move_square(7, 4, 4, 1);
            move_square(4, 1, 1, 4);
            for (int i = 1; i <= 9; i++) for (int j = 1; j <= 12; j++) cube[i][j] = new_cube[i][j];

            turn_square(4, 7, 1);
            turn_square(7, 4, 1);
            turn_square(4, 1, 1);
            turn_square(1, 4, 1);

            turn_square(4, 4, 1);
            turn_square(4, 10, -1);
        }
        else if (dir == -1)
        {
            for (int i = 1; i <= 9; i++) for (int j = 1; j <= 12; j++) new_cube[i][j] = cube[i][j];
            move_square(4, 7, 1, 4);
            move_square(7, 4, 4, 7);
            move_square(4, 1, 7, 4);
            move_square(1, 4, 4, 1);
            for (int i = 1; i <= 9; i++) for (int j = 1; j <= 12; j++) cube[i][j] = new_cube[i][j];

            turn_square(4, 7, -1);
            turn_square(7, 4, -1);
            turn_square(4, 1, -1);
            turn_square(1, 4, -1);

            turn_square(4, 4, -1);
            turn_square(4, 10, 1);
        }
    };

    int n; cin >> n;
    while (n--)
    {
        string s; cin >> s;
        for (auto c : s)
        {
            if (c == '1') horizontal(1, 4);
            if (c == '2') horizontal(1, 5);
            if (c == '3') horizontal(1, 6);
            if (c == '4') horizontal(-1, 4);
            if (c == '5') horizontal(-1, 5);
            if (c == '6') horizontal(-1, 6);
            if (c == '7') vertical(1, 4);
            if (c == '8') vertical(1, 5);
            if (c == '9') vertical(1, 6);
            if (c == 'a') vertical(-1, 4);
            if (c == 'b') vertical(-1, 5);
            if (c == 'c') vertical(-1, 6);
            if (c == 'd') turn(1);
            if (c == 'e') turn(-1);

            print();
        }
    }

    for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++) cout << cube[4 + i][4 + j] << " \n"[j == 2];
}