from collections import deque

UP = (1, 0)
DOWN = (-1, 0)
LEFT = (0, -1)
RIGHT = (0, 1)


class Snake:
    def __init__(self, init_body, init_direction):
        self.body = deque()

        self.body.extendleft(init_body)
        self.direction = init_direction

    def take_step(self, position):
        self.body.append(position)
        self.body.popleft()

    def set_direction(self, direction):
        self.direction = direction

    def head(self):
        return self.body[-1]


class Apple:
    pass


class Game:
    body_char = "O"
    head_char = "X"
    empty_char = " "

    def __init__(self, height, width):
        self.height = height
        self.width = width

        self.snake = Snake([(0, 0), (1, 0), (2, 0), (3, 0)], RIGHT)

    def board_matrix(self):
        board_render = []
        for i in range(self.height):
            row_render = []
            for j in range(self.width):
                row_render.append(None)
            board_render.append(row_render)
        return board_render

    def render(self):
        matrix = self.board_matrix()

        print("+", "-" * self.width * 2, "+", sep="")
        for y in range(self.height):
            print("|", end="")

            for x in range(self.width):
                print(self.empty_char, end="")

                if (y, x) == self.snake.head():
                    print(self.head_char, end="")
                elif (y, x) in self.snake.body:
                    print(self.body_char, end="")
                else:
                    print(" ", end="")

            print("|")

        print("+", "-" * self.width * 2, "+", sep="")


def get_direction():
    while True:
        value = input("Direction to move (WASD): ")
        if value in "WASDwasd":
            return value
        else:
            print("\033[31m Type W, A, S, or D. Nothing else \033[0m")


if __name__ == '__main__':
    get_direction()