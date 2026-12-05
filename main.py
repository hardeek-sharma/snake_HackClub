from collections import deque
import random
import curses

UP = (-1, 0)
DOWN = (1, 0)
LEFT = (0, -1)
RIGHT = (0, 1)


class Snake:
    def __init__(self, init_body, init_direction):
        self.body = deque()

        self.body.extend(init_body)
        self.direction = init_direction

    def take_step(self, position):
        self.body.append(position)
        self.body.popleft()

    def take_step_and_eat(self, position):
        self.body.append(position)

    def set_direction(self, direction):
        self.direction = direction

    def head(self):
        return self.body[-1]


class Apple:
    symbol = "*"
    def __init__(self, coordinate):
        self.coordinate = coordinate
        self.on_board = True


class Game:
    body_char = "O"
    head_char = "X"
    empty_char = " "

    def __init__(self, height, width):
        self.height = height
        self.width = width

        self.middle_path = height // 2

        self.snake = Snake([(self.middle_path, 0), (self.middle_path, 1), (self.middle_path, 2), (self.middle_path, 3)], RIGHT)

        self.apple = Apple((self.middle_path, max(6, self.width // 2)))

    def get_render(self):
        board = [f"+{'-' * self.width * 2}+"]

        for y in range(self.height):
            row = ""
            row += "|"

            for x in range(self.width):
                row += self.empty_char

                if (y, x) == self.snake.head():
                    row += self.head_char
                elif (y, x) in self.snake.body:
                    row += self.body_char
                elif (y, x) == self.apple.coordinate:
                    row += self.apple.symbol
                else:
                    row += " "

            # print("|")
            row += "|"

            board.append(row)

        board.append(f"+{'-' * self.width * 2}+")

        return board

    def place_apple(self):
        coordinates = []
        for y in range(self.height):
            for x in range(self.width):
                if (y, x) not in self.snake.body:
                    coordinates.append((y, x))

        self.apple.coordinate = random.choice(coordinates)


def convert_to_direction(letter_direction):
    if letter_direction in "Ww":
        return UP
    if letter_direction in "Aa":
        return LEFT
    if letter_direction in "Ss":
        return DOWN
    if letter_direction in "Dd":
        return RIGHT
    return None


def valid_direction(direction, snake):
    if snake.direction == UP:
        if direction == DOWN:
            return False
        return True

    if snake.direction == LEFT:
        if direction == RIGHT:
            return False
        return True

    if snake.direction == DOWN:
        if direction == UP:
            return False
        return True

    if snake.direction == RIGHT:
        if direction == LEFT:
            return False
        return True

    return None


def is_death_move(coords, game):
    if coords in game.snake.body:
        return True

    if coords[0] < 0 or coords[0] == game.height:
        return True

    if coords[1] < 0 or coords[1] == game.width:
        return True

    return False


def on_apple(coord, game):
    if coord == game.apple.coordinate:
        return True

    return False


def print_curses(stdscr: curses.window, board):
    for i, row in enumerate(board):
        stdscr.addstr(i, 0, row)


def get_speed(stdscr: curses.window):
    stdscr.clear()
    stdscr.addstr(0,0, "(0.Stop - 1.Slow - 2.Medium - 3.Fast - 4.Flash)")
    stdscr.addstr(1, 0, "What speed would you like the snake to be: ")
    while True:
        key = stdscr.getkey()
        if key in "01234":
            return int(key)


def run_game_continuously(stdscr: curses.window):
    score = 0
    height, width = stdscr.getmaxyx()

    speed = get_speed(stdscr)
    if speed == 0:
        stdscr.timeout(-1)
    elif speed == 1:
        stdscr.timeout(1000)
    elif speed == 2:
        stdscr.timeout(500)
    elif speed == 3:
        stdscr.timeout(100)
    elif speed == 4:
        stdscr.timeout(50)

    game = Game(height - 4, width // 2 - 1)
    print_curses(stdscr, game.get_render())
    stdscr.addstr(game.height + 2, 0, f"SCORE: {score}")
    while True:
        stdscr.refresh()

        snake_direction = stdscr.getch()
        if snake_direction != -1:
            snake_direction = chr(snake_direction)
            snake_direction = convert_to_direction(snake_direction)
            if snake_direction is None:
                snake_direction = game.snake.direction

            if not valid_direction(snake_direction, game.snake):
                snake_direction = game.snake.direction
            else:
                game.snake.set_direction(snake_direction)
        else:
            snake_direction = game.snake.direction


        head_coords = game.snake.head()
        new_coords = (head_coords[0] + snake_direction[0], head_coords[1] + snake_direction[1])

        if is_death_move(new_coords, game):
            stdscr.timeout(-1)
            stdscr.addstr(game.height + 3, 0, "YOU DIED!")
            stdscr.getch()
            break

        if on_apple(new_coords, game):
            score += 1
            stdscr.addstr(game.height + 2, 0, f"SCORE: {score}")
            game.snake.take_step_and_eat(new_coords)
            game.place_apple()
        else:
            game.snake.take_step(new_coords)

        print_curses(stdscr, game.get_render())



if __name__ == '__main__':
    curses.wrapper(run_game_continuously)