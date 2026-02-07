import tkinter as tk
import os
import json
from constants import SOFT_BLUE
from game_button import GameButton

class TitleScreen(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.configure(bg=SOFT_BLUE)
        self.selected_length = 6
        self.selected_num_words = 5
        self.selected_timer = 60
        self.selected_difficulty = "Intermediate"
        self.selected_countdown = 3
        self.selected_joker = "NONE"
        self.length_buttons = {}
        self.num_words_buttons = {}
        self.timer_buttons = {}
        self.difficulty_buttons = {}
        self.countdown_buttons = {}
        self.joker_buttons = {}

        self.load_settings()

        # Canvas for background and title
        self.canvas = tk.Canvas(self, bg=SOFT_BLUE, highlightthickness=0)
        self.canvas.place(x=0, y=0, relwidth=1, relheight=1)

        # Background Image
        # self.bg_image = None
        # bg_path = os.path.join("graphics", "title.png")
        # if os.path.exists(bg_path):
        #     try:
        #         self.bg_image = tk.PhotoImage(file=bg_path)
        #         self.canvas.create_image(0, 0, image=self.bg_image, anchor="nw")
        #     except Exception as e:
        #         print(f"Error loading background image: {e}")

        self.canvas.create_text(600, 100, text="The Typing Scramble Jumbler", font=("Helvetica", 56, "bold"), fill="red")

        # Instructions Frame
        instr_frame = tk.Frame(self, bg="#E3F2FD", bd=2, relief="groove")
        instr_frame.pack(pady=(140, 10), ipadx=20, ipady=10)

        tk.Label(
            instr_frame, 
            text="⚡ SPEED TYPING SCRAMBLER ⚡\nRace against the clock to unscramble words!\nType fast, beat the timer, and become the Jumble Master!", 
            font=("Helvetica", 16, "bold"), 
            bg="#E3F2FD", 
            fg="#0D47A1",
            justify="center"
        ).pack()

        tk.Label(self, text="Select a Bonus (Joker):", font=("Helvetica", 12), bg=SOFT_BLUE, fg="#2962FF").pack()
        
        joker_frame = tk.Frame(self, bg=SOFT_BLUE)
        joker_frame.pack(pady=(5, 10))

        jokers = [
            {'id': 'NONE', 'text': 'No Bonus'},
            {'id': 'FLAT_MULT', 'text': '+4 Mult'},
            {'id': 'VOWEL_CHIPS', 'text': 'Vowels +3 Chips'},
            {'id': 'TIME_MULT', 'text': 'Time Bonus x2'}
        ]

        for joker in jokers:
            bg = "#B0BEC5"
            hover = "#CFD8DC"
            if joker['id'] == self.selected_joker:
                bg = "#4CAF50"
                hover = "#66BB6A"
            
            cmd = lambda j=joker['id']: self.set_joker(j)
            btn = GameButton(joker_frame, text=joker['text'], command=cmd, width=120, height=30, bg_color=bg, hover_color=hover, font_size=11)
            btn.pack(side="left", padx=5)
            self.joker_buttons[joker['id']] = btn

        tk.Label(self, text="Select Difficulty:", font=("Helvetica", 12), bg=SOFT_BLUE, fg="#2962FF").pack()
        
        # Difficulty Button Container
        diff_btn_container = tk.Frame(self, bg=SOFT_BLUE)
        diff_btn_container.pack(pady=(5, 10))

        difficulties = ["Beginner", "Intermediate", "Master"]
        for diff in difficulties:
            bg = "#B0BEC5"
            hover = "#CFD8DC"
            if diff == self.selected_difficulty:
                bg = "#4CAF50"
                hover = "#66BB6A"
            
            cmd = lambda d=diff: self.set_difficulty(d)
            btn = GameButton(diff_btn_container, text=diff, command=cmd, width=90, height=30, 
                             bg_color=bg, hover_color=hover, font_size=11)
            btn.pack(side="left", padx=5)
            self.difficulty_buttons[diff] = btn

        tk.Label(self, text="Select Word Length:", font=("Helvetica", 12), bg=SOFT_BLUE, fg="#2962FF").pack()
        
        # Button Container
        btn_container = tk.Frame(self, bg=SOFT_BLUE)
        btn_container.pack(pady=(5, 10))

        # Create buttons 3-12
        for i in range(3, 13):
            # Default colors
            bg = "#B0BEC5"
            hover = "#CFD8DC"
            if i == self.selected_length:
                bg = "#4CAF50"
                hover = "#66BB6A"
            
            cmd = lambda l=i: self.set_length(l)
            btn = GameButton(btn_container, text=str(i), command=cmd, width=30, height=30, 
                             bg_color=bg, hover_color=hover, font_size=11)
            btn.pack(side="left", padx=3)
            self.length_buttons[i] = btn

        tk.Label(self, text="Select Number of Words:", font=("Helvetica", 12), bg=SOFT_BLUE, fg="#2962FF").pack(pady=(10, 0))
        
        # Num Words Button Container
        num_btn_container = tk.Frame(self, bg=SOFT_BLUE)
        num_btn_container.pack(pady=(5, 10))

        # Create buttons 3-8
        for i in range(3, 9):
            # Default colors
            bg = "#B0BEC5"
            hover = "#CFD8DC"
            if i == self.selected_num_words:
                bg = "#4CAF50"
                hover = "#66BB6A"
            
            cmd = lambda n=i: self.set_num_words(n)
            btn = GameButton(num_btn_container, text=str(i), command=cmd, width=30, height=30, 
                             bg_color=bg, hover_color=hover, font_size=11)
            btn.pack(side="left", padx=3)
            self.num_words_buttons[i] = btn

        tk.Label(self, text="Select Timer (Seconds):", font=("Helvetica", 12), bg=SOFT_BLUE, fg="#2962FF").pack(pady=(10, 0))

        # Timer Button Container
        timer_btn_container = tk.Frame(self, bg=SOFT_BLUE)
        timer_btn_container.pack(pady=(5, 10))

        timer_values = [15, 30, 45, 60, 75, 90, 105, 120]
        for val in timer_values:
            bg = "#B0BEC5"
            hover = "#CFD8DC"
            if val == self.selected_timer:
                bg = "#4CAF50"
                hover = "#66BB6A"
            
            cmd = lambda v=val: self.set_timer(v)
            btn = GameButton(timer_btn_container, text=str(val), command=cmd, width=30, height=30, 
                             bg_color=bg, hover_color=hover, font_size=9)
            btn.pack(side="left", padx=3)
            self.timer_buttons[val] = btn

        tk.Label(self, text="Select Countdown (Seconds):", font=("Helvetica", 12), bg=SOFT_BLUE, fg="#2962FF").pack(pady=(10, 0))

        # Countdown Button Container
        count_btn_container = tk.Frame(self, bg=SOFT_BLUE)
        count_btn_container.pack(pady=(5, 10))

        countdowns = [1, 3, 5, 10]
        for val in countdowns:
            bg = "#B0BEC5"
            hover = "#CFD8DC"
            if val == self.selected_countdown:
                bg = "#4CAF50"
                hover = "#66BB6A"
            
            cmd = lambda v=val: self.set_countdown(v)
            btn = GameButton(count_btn_container, text=str(val), command=cmd, width=30, height=30, 
                             bg_color=bg, hover_color=hover, font_size=9)
            btn.pack(side="left", padx=3)
            self.countdown_buttons[val] = btn

        GameButton(
            self, text="START GAME", command=self.start_game_action,
            width=180, height=50, bg_color="#f44336", hover_color="#EF5350", font_size=16
        ).pack(pady=(10, 5))

        GameButton(
            self, text="HIGH SCORES", command=self.show_high_scores,
            width=180, height=50, bg_color="#2196F3", hover_color="#42A5F5", font_size=16
        ).pack(pady=(5, 10))

    def set_length(self, length):
        self.selected_length = length
        for i, btn in self.length_buttons.items():
            if i == length:
                btn.bg_color = "#4CAF50"
                btn.hover_color = "#66BB6A"
                btn.itemconfig(btn.rect, fill="#4CAF50")
            else:
                btn.bg_color = "#B0BEC5"
                btn.hover_color = "#CFD8DC"
                btn.itemconfig(btn.rect, fill="#B0BEC5")

    def set_num_words(self, num):
        self.selected_num_words = num
        for i, btn in self.num_words_buttons.items():
            if i == num:
                btn.bg_color = "#4CAF50"
                btn.hover_color = "#66BB6A"
                btn.itemconfig(btn.rect, fill="#4CAF50")
            else:
                btn.bg_color = "#B0BEC5"
                btn.hover_color = "#CFD8DC"
                btn.itemconfig(btn.rect, fill="#B0BEC5")

    def set_timer(self, val):
        self.selected_timer = val
        for v, btn in self.timer_buttons.items():
            if v == val:
                btn.bg_color = "#4CAF50"
                btn.hover_color = "#66BB6A"
                btn.itemconfig(btn.rect, fill="#4CAF50")
            else:
                btn.bg_color = "#B0BEC5"
                btn.hover_color = "#CFD8DC"
                btn.itemconfig(btn.rect, fill="#B0BEC5")

    def set_difficulty(self, diff):
        self.selected_difficulty = diff
        for d, btn in self.difficulty_buttons.items():
            if d == diff:
                btn.bg_color = "#4CAF50"
                btn.hover_color = "#66BB6A"
                btn.itemconfig(btn.rect, fill="#4CAF50")
            else:
                btn.bg_color = "#B0BEC5"
                btn.hover_color = "#CFD8DC"
                btn.itemconfig(btn.rect, fill="#B0BEC5")

    def set_countdown(self, val):
        self.selected_countdown = val
        for v, btn in self.countdown_buttons.items():
            if v == val:
                btn.bg_color = "#4CAF50"
                btn.hover_color = "#66BB6A"
                btn.itemconfig(btn.rect, fill="#4CAF50")
            else:
                btn.bg_color = "#B0BEC5"
                btn.hover_color = "#CFD8DC"
                btn.itemconfig(btn.rect, fill="#B0BEC5")

    def set_joker(self, joker_id):
        self.selected_joker = joker_id
        for j_id, btn in self.joker_buttons.items():
            if j_id == joker_id:
                btn.bg_color = "#4CAF50"
                btn.hover_color = "#66BB6A"
                btn.itemconfig(btn.rect, fill="#4CAF50")
            else:
                btn.bg_color = "#B0BEC5"
                btn.hover_color = "#CFD8DC"
                btn.itemconfig(btn.rect, fill="#B0BEC5")
    
    def load_settings(self):
        try:
            with open("options.json", "r") as f:
                data = json.load(f)
                self.selected_length = data.get("length", 6)
                self.selected_num_words = data.get("num_words", 5)
                self.selected_timer = data.get("timer", 60)
                self.selected_difficulty = data.get("difficulty", "Intermediate")
                self.selected_countdown = data.get("countdown", 3)
                self.selected_joker = data.get("joker", "NONE")
        except FileNotFoundError:
            pass

    def save_settings(self):
        data = {
            "length": self.selected_length,
            "num_words": self.selected_num_words,
            "timer": self.selected_timer,
            "difficulty": self.selected_difficulty,
            "countdown": self.selected_countdown,
            "joker": self.selected_joker
        }
        with open("options.json", "w") as f:
            json.dump(data, f)

    def start_game_action(self):
        self.save_settings()
        self.controller.start_game(self.selected_length, self.selected_num_words, self.selected_timer, self.selected_difficulty, self.selected_countdown, self.selected_joker)

    def show_high_scores(self):
        popup = tk.Toplevel(self)
        popup.title("High Scores")
        popup.geometry("400x600")
        popup.configure(bg=SOFT_BLUE)
        popup.resizable(False, False)

        tk.Label(popup, text="High Scores", font=("Helvetica", 32, "bold"), bg=SOFT_BLUE, fg="#333").pack(pady=20)

        scores_frame = tk.Frame(popup, bg=SOFT_BLUE)
        scores_frame.pack(fill="both", expand=True, padx=20)

        try:
            with open("highscores.txt", "r") as f:
                scores = [line.strip() for line in f.readlines() if line.strip()]
                try:
                    scores.sort(key=lambda x: int(x), reverse=True)
                except ValueError:
                    pass
                
                for i, score in enumerate(scores[:10]):
                    tk.Label(scores_frame, text=f"{i+1}. {score}", font=("Helvetica", 18), bg=SOFT_BLUE, fg="#555").pack(pady=5)
                if not scores:
                    tk.Label(scores_frame, text="No scores yet!", font=("Helvetica", 16, "italic"), bg=SOFT_BLUE, fg="#666").pack(pady=20)
        except FileNotFoundError:
            tk.Label(scores_frame, text="No scores yet!", font=("Helvetica", 16, "italic"), bg=SOFT_BLUE, fg="#666").pack(pady=20)

        GameButton(popup, text="Close", command=popup.destroy, width=150, height=50, bg_color="#f44336", hover_color="#EF5350", font_size=16).pack(pady=20)