import tkinter as tk
import random
import os
from constants import SOFT_BLUE
from game_button import GameButton

class GameScreen(tk.Frame):
    def __init__(self, parent, controller, words, joker="NONE"):
        super().__init__(parent)
        self.controller = controller
        self.configure(bg=SOFT_BLUE)
        self.words_to_play = words
        self.joker = joker

        self.rows = []
        self.timer_id = None
        self.time_left = getattr(controller, 'timer_value', 60)
        self.initial_time = self.time_left
        self.game_active = False
        self.current_row = 0
        self.current_col = 0

        HEADER_COLOR = "#BBDEFB"

        # Header Section
        self.header_frame = tk.Frame(self, bg=HEADER_COLOR)
        self.header_frame.pack(side="top", fill="x")

        # Configure grid for header (Left, Center, Right)
        self.header_frame.grid_columnconfigure(0, weight=1)
        self.header_frame.grid_columnconfigure(1, weight=1)
        self.header_frame.grid_columnconfigure(2, weight=1)

        # --- Left Frame (Timer) ---
        self.header_left = tk.Frame(self.header_frame, bg=HEADER_COLOR)
        self.header_left.grid(row=0, column=0, sticky="nsew")

        self.lbl_timer_title = tk.Label(self.header_left, text="Time", font=("Helvetica", 14), bg=HEADER_COLOR, fg="#0D47A1")
        self.lbl_timer_title.pack(pady=(10, 0))
        self.lbl_timer_val = tk.Label(self.header_left, text=str(self.time_left), font=("Helvetica", 40, "bold"), bg=HEADER_COLOR, fg="#0D47A1")
        self.lbl_timer_val.pack(pady=(0, 10))

        # --- Center Frame (Status) ---
        self.header_center = tk.Frame(self.header_frame, bg=HEADER_COLOR)
        self.header_center.grid(row=0, column=1, sticky="nsew")

        self.lbl_status = tk.Label(self.header_center, text="Get Ready", font=("Helvetica", 24, "bold"), bg=HEADER_COLOR, fg="#333")
        self.lbl_status.pack(pady=(10, 0))
        self.lbl_center_info = tk.Label(self.header_center, text="", font=("Helvetica", 40, "bold"), bg=HEADER_COLOR, fg="#FF5722")
        self.lbl_center_info.pack(pady=(0, 10))

        # --- Right Frame (Score) ---
        self.header_right = tk.Frame(self.header_frame, bg=HEADER_COLOR)
        self.header_right.grid(row=0, column=2, sticky="nsew")

        self.lbl_score_title = tk.Label(self.header_right, text="Score", font=("Helvetica", 14), bg=HEADER_COLOR, fg="red")
        self.lbl_score_title.pack(pady=(10, 0))
        self.lbl_score_val = tk.Label(self.header_right, text="0", font=("Helvetica", 40, "bold"), bg=HEADER_COLOR, fg="red")
        self.lbl_score_val.pack(pady=(0, 10))

        # Separator
        tk.Frame(self, height=2, bg="#555").pack(side="top", fill="x")

        # Container for the 5 words
        self.words_frame = tk.Frame(self, bg=SOFT_BLUE)
        self.words_frame.pack(side="top", pady=20, fill="x")

        # Initialize words
        self.init_words()

        btn_frame = tk.Frame(self, bg=SOFT_BLUE)
        btn_frame.pack(side="bottom", pady=20)

        self.finish_btn = GameButton(btn_frame, text="Finish Game", command=self.submit_game, width=200, height=50, bg_color="#FF9800", hover_color="#FFA726", font_size=16)
        self.finish_btn.pack()
        self.finish_btn.disable() # Disable initially

        # Start Countdown
        self.countdown_val = getattr(controller, 'countdown_value', 3)
        
        if self.rows and self.rows[0]["entries"]:
            self.rows[0]["entries"][0].config(disabledbackground="#FFF59D")

        self.run_countdown()

    def init_words(self):
        selected_words = self.words_to_play

        vcmd = (self.register(self.validate_input), '%P')

        for i, word in enumerate(selected_words):
            # Scramble
            chars = list(word)
            random.shuffle(chars)
            while "".join(chars) == word and len(chars) > 1:
                random.shuffle(chars)
            scrambled = " ".join(chars)

            # Row UI
            row = tk.Frame(self.words_frame, bg=SOFT_BLUE)
            row.pack(fill="x", pady=5)
            
            # Configure grid for centering
            row.grid_columnconfigure(0, weight=1, uniform="side_cols")
            row.grid_columnconfigure(1, weight=0) # Center (Boxes)
            row.grid_columnconfigure(2, weight=1, uniform="side_cols")

            tk.Label(row, text=scrambled, font=("Courier", 21, "bold"), bg=SOFT_BLUE, fg="#333", anchor="e").grid(row=0, column=0, sticky="e", padx=10)
            
            # Container for letter boxes
            box_frame = tk.Frame(row, bg=SOFT_BLUE)
            box_frame.grid(row=0, column=1, padx=10)
            
            row_entries = []
            for j in range(len(word)):
                e = tk.Entry(box_frame, font=("Helvetica", 27, "bold"), width=2, justify="center",
                             validate="key", validatecommand=vcmd, relief="solid", bd=1, state="disabled")
                e.pack(side="left", padx=2)
                e.config(disabledbackground="white", disabledforeground="black") # Keep look clean
                
                # Bindings for custom control
                e.bind("<Button-1>", lambda event: "break") # Disable mouse click
                e.bind("<Key>", lambda event, r=i, c=j: self.handle_keypress(event, r, c))
                e.bind("<BackSpace>", lambda event, r=i, c=j: self.handle_backspace(event, r, c))
                
                row_entries.append(e)
            
            # Label to show correct word after guessing
            result_label = tk.Label(row, text="", font=("Helvetica", 21, "bold"), bg=SOFT_BLUE, fg="#333", anchor="w")
            result_label.grid(row=0, column=2, sticky="w", padx=10)

            self.rows.append({
                "target": word, 
                "entries": row_entries, 
                "result_label": result_label
            })

    def run_countdown(self):
        if self.countdown_val > 0:
            self.lbl_center_info.config(text=str(self.countdown_val))
            self.countdown_val -= 1
            self.after(1000, self.run_countdown)
        elif self.countdown_val == 0:
            self.lbl_center_info.config(text="GO!")
            self.countdown_val -= 1
            self.after(1000, self.run_countdown)
        else:
            self.start_game_logic()

    def start_game_logic(self):
        self.lbl_status.config(text="Playing")
        self.lbl_center_info.config(text="")
        self.game_active = True
        self.finish_btn.enable()
        
        # Enable all rows
        self.current_row = 0
        self.current_col = 0
        for row in self.rows:
            for e in row["entries"]:
                e.config(state="normal", disabledbackground="white")
        
        self.set_focus()
        self.update_timer()

    def set_focus(self):
        if 0 <= self.current_row < len(self.rows):
            entries = self.rows[self.current_row]["entries"]
            if 0 <= self.current_col < len(entries):
                entries[self.current_col].focus_set()

    def validate_input(self, P):
        # Only allow if triggered programmatically or valid alpha
        if len(P) == 0: return True
        if len(P) == 1 and P.isalpha(): return True
        return False

    def handle_keypress(self, event, row, col):
        if not self.game_active: return "break"
        
        # If user presses a character key
        if event.char.isalpha():
            # Enforce current cursor position (prevent typing in wrong box if focus drifted)
            if row != self.current_row or col != self.current_col:
                self.set_focus()
                return "break"

            entry = self.rows[row]["entries"][col]
            entry.delete(0, tk.END)
            entry.insert(0, event.char.upper())
            
            # Move Cursor
            self.advance_cursor()
            return "break" # Prevent default behavior
        
        return "break" # Ignore other keys

    def handle_backspace(self, event, row, col):
        if not self.game_active: return "break"
        
        # If we are not at the current cursor, force focus back
        # Exception: If we are at the start of a word, we might want to backspace into previous word
        
        entry = self.rows[row]["entries"][col]
        
        # If current box has text, delete it. 
        # If empty, move back and delete that one.
        if entry.get():
            entry.delete(0, tk.END)
            # Stay on this box so user can retype, OR move back?
            # Standard behavior: Backspace deletes char before cursor. 
            # Here cursor is ON the char. So delete and stay is usually expected, 
            # BUT prompt says "backspace button" moves cursor left usually.
            # Let's delete and move back if we were at the "next" empty spot, 
            # but here we are always ON the spot.
            # Let's adopt: Delete current, move back one step (unless at very start).
            self.retreat_cursor(delete_current=False) 
        else:
            self.retreat_cursor(delete_current=True)
            
        return "break"

    def process_row(self, row_idx):
        row_data = self.rows[row_idx]
        target = row_data["target"]
        entries = row_data["entries"]
        
        for i, entry in enumerate(entries):
            letter = entry.get().upper()
            # Disable and colorize
            if letter == target[i]:
                entry.config(state="disabled", disabledforeground="#2E7D32") # Green
            else:
                entry.config(state="disabled", disabledforeground="#C62828") # Red
        
        row_data["result_label"].config(text=target)
        
        # Update Score
        chips, mult = self.calculate_current_score()
        self.lbl_score_val.config(text=f"{int(chips * mult)}")
        self.pulse_score()

    def advance_cursor(self):
        # Move to next column
        self.current_col += 1
        
        # Check if we exceeded current row
        if self.current_col >= len(self.rows[self.current_row]["entries"]):
            # Move to next row
            self.process_row(self.current_row)
            
            self.current_row += 1
            self.current_col = 0
            
            # Check if game over
            if self.current_row >= len(self.rows):
                self.submit_game()
                return
        
        self.set_focus()

    def retreat_cursor(self, delete_current=False):
        if delete_current:
            # Move back first, then delete
            if self.current_col > 0:
                self.current_col -= 1
            elif self.current_row > 0:
                # Do not allow going back to a previous row as it is now locked/processed
                return
            else:
                # At very start (0,0), nothing to do
                return
                
            # Delete content at new position
            self.rows[self.current_row]["entries"][self.current_col].delete(0, tk.END)
        else:
            # Just move back (content was already deleted at current pos)
            if self.current_col > 0:
                self.current_col -= 1
            elif self.current_row > 0:
                self.current_row -= 1
                self.current_col = len(self.rows[self.current_row]["entries"]) - 1
        
        self.set_focus()

    def update_timer(self):
        if not self.game_active: return
        
        if self.time_left > 40:
            color = "#2E7D32" # Green
        elif self.time_left > 20:
            color = "#F9A825" # Yellow
        else:
            color = "#C62828" # Red
            
        self.lbl_timer_val.config(text=str(self.time_left), fg=color)
        if self.time_left > 0:
            self.time_left -= 1
            self.timer_id = self.after(1000, self.update_timer)
        else:
            self.submit_game()

    def pulse_score(self):
        # Pulse animation: Scale up and brighten
        self.lbl_score_val.config(font=("Helvetica", 48, "bold"), fg="#FF5252")
        self.after(100, lambda: self.lbl_score_val.config(font=("Helvetica", 40, "bold"), fg="red"))

    def calculate_current_score(self):
        chips = 0
        mult = 1.0
        
        # Scrabble-like letter values
        LETTER_VALUES = {
            'A': 1, 'B': 3, 'C': 3, 'D': 2, 'E': 1, 'F': 4, 'G': 2, 'H': 4, 'I': 1, 'J': 8, 'K': 5, 'L': 1, 'M': 3, 
            'N': 1, 'O': 1, 'P': 3, 'Q': 10, 'R': 1, 'S': 1, 'T': 1, 'U': 1, 'V': 4, 'W': 4, 'X': 8, 'Y': 4, 'Z': 10
        }
        VOWELS = "AEIOU"

        # Apply Joker Bonus for Flat Mult
        if self.joker == 'FLAT_MULT':
            mult += 4

        for row in self.rows:
            target = row["target"]
            entries = row["entries"]
            guess_chars = [e.get().upper() for e in entries]
            guess = "".join(guess_chars)
            
            if guess == target:
                mult += 1.0
            
            for i, char in enumerate(target):
                if i < len(guess_chars) and guess_chars[i] == char:
                    chip_value = LETTER_VALUES.get(char, 1)
                    if self.joker == 'VOWEL_CHIPS' and char in VOWELS:
                        chip_value += 3
                    chips += chip_value
        return chips, mult

    def submit_game(self):
        if not self.game_active: return
        self.game_active = False
        
        if self.timer_id:
            self.after_cancel(self.timer_id)
            
        correct_count = 0
        correct_letters = 0
        
        # Calculate Base Score
        chips, mult = self.calculate_current_score()

        for row in self.rows:
            target = row["target"]
            entries = row["entries"]
            
            # Disable entries
            for e in entries:
                e.config(state="disabled")
            
            guess_chars = [e.get().upper() for e in entries]
            guess = "".join(guess_chars)
            
            if guess == target:
                correct_count += 1
            
            # Calculate Chips for correct letters
            for i, char in enumerate(target):
                if i < len(guess_chars) and guess_chars[i] == char:
                    correct_letters += 1
        
        # Time Bonus to Mult (e.g. 0.1 Mult per second left)
        time_bonus_mult = self.time_left * 0.1
        # Apply Joker Bonus for Time Mult
        if self.joker == 'TIME_MULT':
            time_bonus_mult *= 2
        mult += time_bonus_mult

        total_score = int(chips * mult)
            
        # Update UI
        self.lbl_status.config(text="Game Over", fg="#0D47A1")
        
        self.lbl_timer_title.config(text="Time Taken")
        self.lbl_score_title.config(text="Total Score")
        
        time_taken = self.initial_time - self.time_left
        self.lbl_timer_val.config(text=str(time_taken))
        
        stats_text = f"Chips: {chips}\nMult: {mult:.1f}x"
        self.lbl_center_info.config(text=stats_text, font=("Helvetica", 20, "bold"), fg="#1B5E20")
        self.lbl_score_val.config(text=f"{total_score}", font=("Helvetica", 32, "bold"))
        self.pulse_score()
        
        # Save High Score
        try:
            scores = []
            if os.path.exists("highscores.txt"):
                with open("highscores.txt", "r") as f:
                    scores = [int(line.strip()) for line in f.readlines() if line.strip().isdigit()]
            
            scores.append(total_score)
            scores.sort(reverse=True)
            scores = scores[:10] # Keep top 10
            
            with open("highscores.txt", "w") as f:
                for score in scores:
                    f.write(f"{score}\n")
        except Exception as e:
            print(f"Error saving high score: {e}")

        # Replace button
        parent = self.finish_btn.master
        self.finish_btn.destroy()
        
        self.finish_btn = GameButton(parent, text="Return to Menu", command=self.controller.show_title_screen, 
                                     width=200, height=50, bg_color="#FF9800", hover_color="#FFA726", font_size=16)
        self.finish_btn.pack(side="left", padx=10)

        self.retry_btn = GameButton(parent, text="Retry", command=self.controller.retry_game, 
                                     width=200, height=50, bg_color="#2196F3", hover_color="#42A5F5", font_size=16)
        self.retry_btn.pack(side="left", padx=10)
        
    def destroy(self):
        if self.timer_id:
            self.after_cancel(self.timer_id)
        super().destroy()