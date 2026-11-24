#include "../include/board.hpp"

#include <iostream>
#include <string>

int main() {
    char option = '0';
    while (option != 'y' && option != 'n') {
        std::cout << "Would you like to go first? (y/n): ";
        std::cin >> option;
        std::cout << std::endl;
    }

    bool isPlayerFirst = false;
    if (option == 'y') {
        isPlayerFirst = true;
    }

    int timeLimit = -1;
    std::cout << "How long should the computer think about its moves (in seconds)? : ";
    std::cin >> timeLimit;
    std::cout << std::endl;

    Board board;
    board.print_board();

    std::string move;
    bool valid = false;
    if (isPlayerFirst) {
        while (!valid) {
            std::cout << "Choose your next move: ";
            std::cin >> move;
            std::cout << std::endl;

            valid = board.move('O', move);

            if (!valid) {
                std::cout << "Invalid move" << std::endl;
            }
        }
        board.print_board();
    }

    char w = ' ';
    int iteration = 5;
    while (w == ' ') {
        // bot move
        std::string bot_move = "A" + std::to_string(iteration);
        board.move('X', bot_move);

        board.print_board();
        w = board.check_for_winner();
        if (w == 'X') break;

        // user move
        bool valid = false;
        while (!valid) {
            std::cout << "Choose your next move: ";
            std::cin >> move;
            std::cout << std::endl;

            valid = board.move('O', move);

            if (!valid) {
                std::cout << "Invalid move" << std::endl;
            }
        }
        board.print_board();

        w = board.check_for_winner();
        if (w == 'O') break;
        iteration--;
    }
    
    if (w == 'O') {
        std::cout << "You win!" << std::endl;
    }
    else {
        std::cout << "You lose!" << std::endl;
    }
    std::cout << "Game Over!" << std::endl;
}