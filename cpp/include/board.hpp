#pragma once

#include <vector>
#include <string>

class Board {
public:
    Board() : grid_(8, std::vector<char>(8, '-')) {}

    static std::pair<int, int> parse_move(const std::string& input);
    bool move(char m, std::string input);
    void print_board() const;
    char check_for_winner() const;

private:
    std::vector<std::vector<char>> grid_;
};