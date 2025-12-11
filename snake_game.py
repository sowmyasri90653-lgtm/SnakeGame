import tkinter as tk
import random

# Game Config
WIDTH = 500
HEIGHT = 500
SEG_SIZE = 20
IN_GAME = True

# Directions
MOVE_INCREMENT = SEG_SIZE
DIRECTIONS = {"Up": (0, -MOVE_INCREMENT), "Down": (0, MOVE_INCREMENT),
              "Left": (-MOVE_INCREMENT, 0), "Right": (MOVE_INCREMENT, 0)}

class Snake(tk.Canvas):
    def __init__(self):
        super().__init__(width=WIDTH, height=HEIGHT, background="black", highlightthickness=0)
        self.snake_positions = [(100,100), (80,100), (60,100)]
        self.food_position = self.set_new_food_position()
        self.direction = "Right"
        self.bind_all("<Key>", self.on_key_press)
        self.load_objects()
        self.after(100, self.perform_actions)

    def load_objects(self):
        self.delete("all")
        # Draw snake
        for x, y in self.snake_positions:
            self.create_rectangle(x, y, x+SEG_SIZE, y+SEG_SIZE, fill="green", tag="snake")
        # Draw food
        fx, fy = self.food_position
        self.create_oval(fx, fy, fx+SEG_SIZE, fy+SEG_SIZE, fill="red", tag="food")

    def set_new_food_position(self):
        while True:
            x = random.randint(0, (WIDTH-SEG_SIZE)//SEG_SIZE) * SEG_SIZE
            y = random.randint(0, (HEIGHT-SEG_SIZE)//SEG_SIZE) * SEG_SIZE
            if (x, y) not in self.snake_positions:
                return (x, y)

    def perform_actions(self):
        global IN_GAME
        if IN_GAME:
            self.move_snake()
            if self.check_collisions():
                IN_GAME = False
                self.create_text(WIDTH/2, HEIGHT/2, text="GAME OVER", fill="white", font=("Arial", 24))
            else:
                self.load_objects()
                self.after(100, self.perform_actions)

    def move_snake(self):
        head_x, head_y = self.snake_positions[0]
        move_x, move_y = DIRECTIONS[self.direction]
        new_head = (head_x + move_x, head_y + move_y)
        self.snake_positions = [new_head] + self.snake_positions[:-1]

        # Check if snake eats food
        if new_head == self.food_position:
            self.snake_positions.append(self.snake_positions[-1])
            self.food_position = self.set_new_food_position()

    def check_collisions(self):
        head_x, head_y = self.snake_positions[0]
        # Wall collision
        if head_x < 0 or head_x >= WIDTH or head_y < 0 or head_y >= HEIGHT:
            return True
        # Self collision
        if (head_x, head_y) in self.snake_positions[1:]:
            return True
        return False

    def on_key_press(self, e):
        if e.keysym in DIRECTIONS:
            self.direction = e.keysym

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Snake Game")
    game = Snake()
    game.pack()
    root.mainloop()
