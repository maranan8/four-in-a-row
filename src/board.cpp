#include "../include/board.hpp"

#include <vector>
#include <iostream>
#include <string>
#include <cctype>

void Board::print_board() const {
    std::cout << " ";
    for (int i = 1; i < 9; i++) {
        std::cout << " " << i;
    }
    std::cout << std::endl;

    for (int m = 0; m < 8; m++) {
        std::cout << static_cast<char>('A' + m);
        for (int n = 0; n < 8; n++) {
            std::cout << " " << grid_[m][n];
        }
        std::cout << std::endl;
    }
    std::cout << std::endl;
}

std::pair<int, int> Board::parse_move(const std::string& input) {
    std::pair<int, int> result = {-1, -1};
    if (input.length() == 2 && std::isalpha(input.at(0)) && std::isdigit(input.at(1))) {
        result.first = std::toupper(static_cast<unsigned char>(input.at(0))) - 'A';
        result.second = input.at(1) - '0' - 1;
    }
    return result;

}

bool Board::move(char m, std::string input) {
    std::pair<int, int> coords = parse_move(input);
    if (coords.first >= 0 && coords.first < 8 &&
        coords.second >= 0 && coords.second < 8 &&
        grid_[coords.first][coords.second] == '-') {
        grid_[coords.first][coords.second] = m;
        return true;
    }
    else {
        return false;
    }
}

char Board::check_for_winner() const {
    int rows = 8;
    int cols = 8;

    for (int r = 0; r < 8; ++r) {
        for (int c = 0; c < 8; ++c) {
            int current = grid_[r][c];
            
            if (current != 'X' && current != 'O') continue;

            // 1. Check Horizontal
            if (c <= cols - 4) {
                if (current == grid_[r][c + 1] &&
                    current == grid_[r][c + 2] &&
                    current == grid_[r][c + 3]) {
                    return current;
                }
            }

            // 2. Check Vertical
            if (r <= rows - 4) {
                if (current == grid_[r + 1][c] &&
                    current == grid_[r + 2][c] &&
                    current == grid_[r + 3][c]) {
                    return current;
                }
            }
        }
    }

    return ' ';
}