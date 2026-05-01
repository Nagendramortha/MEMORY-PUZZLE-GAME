import tkinter as tk
import random

# ---------------- SETTINGS ---------------- #
ROWS = 4
COLS = 4
TIME_LIMIT = 60

# ✅ 16 cards (8 pairs) → matches 4x4 grid
CARD_VALUES = [
    '🍎','🍎','🍌','🍌',
    '🍇','🍇','🍉','🍉',
    '🍓','🍓','🍍','🍍',
    '🥝','🥝','🍒','🍒'
]


# ---------------- GAME CLASS ---------------- #
class MemoryGame:
    def __init__(self, root):
        self.root = root
        self.root.title("🧠 Memory Puzzle Game")
        self.root.geometry("400x520")
        self.root.resizable(False, False)

        # Game variables
        self.buttons = []
        self.first_card = None
        self.second_card = None
        self.lock = False
        self.moves = 0
        self.matches = 0
        self.time_left = TIME_LIMIT

        self.create_ui()
        self.start_game()

    # ---------------- UI ---------------- #
    def create_ui(self):
        self.info_label = tk.Label(self.root, text="", font=("Arial", 12))
        self.info_label.pack(pady=10)

        self.frame = tk.Frame(self.root)
        self.frame.pack()

        # Create grid buttons
        for i in range(ROWS):
            for j in range(COLS):
                idx = i * COLS + j
                btn = tk.Button(
                    self.frame,
                    text="?",
                    width=6,
                    height=3,
                    font=("Arial", 14),
                    command=lambda idx=idx: self.flip_card(idx)
                )
                btn.grid(row=i, column=j, padx=5, pady=5)
                self.buttons.append(btn)

        self.restart_btn = tk.Button(
            self.root,
            text="🔄 Restart",
            command=self.start_game
        )
        self.restart_btn.pack(pady=10)

    # ---------------- START GAME ---------------- #
    def start_game(self):
        self.cards = CARD_VALUES.copy()
        random.shuffle(self.cards)

        # Safety check (professional)
        if len(self.cards) != len(self.buttons):
            raise ValueError("Card count must match number of buttons!")

        for btn in self.buttons:
            btn.config(text="?", state="normal")

        self.first_card = None
        self.second_card = None
        self.moves = 0
        self.matches = 0
        self.time_left = TIME_LIMIT

        self.update_timer()

    # ---------------- TIMER ---------------- #
    def update_timer(self):
        self.info_label.config(
            text=f"Moves: {self.moves} | Matches: {self.matches} | Time: {self.time_left}s"
        )

        if self.matches == len(self.cards) // 2:
            self.end_game("🎉 You Won!")
            return

        if self.time_left <= 0:
            self.end_game("⏰ Time's Up!")
            return

        self.time_left -= 1
        self.root.after(1000, self.update_timer)

    # ---------------- FLIP CARD ---------------- #
    def flip_card(self, index):
        if self.lock:
            return

        if self.buttons[index]["text"] != "?":
            return

        self.buttons[index].config(text=self.cards[index])

        if self.first_card is None:
            self.first_card = index
        else:
            self.second_card = index
            self.moves += 1
            self.lock = True
            self.root.after(700, self.check_match)

    # ---------------- CHECK MATCH ---------------- #
    def check_match(self):
        if self.cards[self.first_card] == self.cards[self.second_card]:
            self.matches += 1
        else:
            self.buttons[self.first_card].config(text="?")
            self.buttons[self.second_card].config(text="?")

        self.first_card = None
        self.second_card = None
        self.lock = False

    # ---------------- END GAME ---------------- #
    def end_game(self, message):
        for btn in self.buttons:
            btn.config(state="disabled")

        result_label = tk.Label(
            self.root,
            text=message,
            font=("Arial", 16, "bold"),
            fg="green"
        )
        result_label.pack(pady=10)


# ---------------- RUN ---------------- #
if __name__ == "__main__":
    root = tk.Tk()
    game = MemoryGame(root)
    root.mainloop()