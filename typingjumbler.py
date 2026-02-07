import tkinter as tk
from tkinter import messagebox
import os
import urllib.request
import ssl
import random
from title_screen import TitleScreen
from game_screen import GameScreen
from result_screen import ResultScreen

class JumbleApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Python Jumble")
        self.geometry("1200x800")
        self.resizable(False, False)

        # Game State
        self.score = 0
        self.total_rounds = 5  # Number of words per game
        self.current_round = 0
        
        # Load words
        self.word_cache = {}
        self.all_words = []
        self.word_list = []
        
        # Container for frames
        self.container = tk.Frame(self)
        self.container.pack(side="top", fill="both", expand=True)
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

        self.frames = {}
        
        # Initialize Screens
        self.show_title_screen(animate=False)

    def load_words(self, difficulty):
        """
        Loads words from the internet (full dictionary) or falls back to local.
        """
        urls = {
            "Beginner": "https://raw.githubusercontent.com/first20hours/google-10000-english/master/google-10000-english-usa-no-swears-short.txt",
            "Intermediate": "https://raw.githubusercontent.com/first20hours/google-10000-english/master/google-10000-english-no-swears.txt",
            "Master": "https://raw.githubusercontent.com/dwyl/english-words/master/words_alpha.txt"
        }
        
        url = urls.get(difficulty, urls["Intermediate"])
        print(f"Loading {difficulty} list...")
        
        try:
            # Create unverified context to avoid SSL errors on some Mac Python installs
            context = ssl._create_unverified_context()
            # Try downloading first
            with urllib.request.urlopen(url, context=context, timeout=10) as response:
                data = response.read().decode('utf-8')
                words = [line.strip().upper() for line in data.splitlines() if line.strip()]
            return words
        except Exception as e:
            print(f"Download failed: {e}. Checking local file...")
            # Fallback to local file
            if os.path.exists("words.txt"):
                with open("words.txt", "r") as f:
                    return [line.strip().upper() for line in f if line.strip()]
            
            return []

    def show_title_screen(self, animate=True):
        def switch():
            self.clear_frames()
            frame = TitleScreen(self.container, self)
            frame.grid(row=0, column=0, sticky="nsew")
            
        if animate:
            self.animate_transition(switch)
        else:
            switch()

    def start_game(self, word_length=6, num_words=5, timer_value=60, difficulty="Intermediate", countdown_value=3, joker="NONE", specific_words=None):
        # Store params for retry
        self.last_params = {
            "word_length": word_length,
            "num_words": num_words,
            "timer_value": timer_value,
            "difficulty": difficulty,
            "countdown_value": countdown_value,
            "joker": joker
        }

        if specific_words:
            self.current_game_words = specific_words
        else:
            # Load words if not in cache
            if difficulty not in self.word_cache:
                self.word_cache[difficulty] = self.load_words(difficulty)
            self.all_words = self.word_cache[difficulty]

            # Filter words based on selected length
            subset = [w for w in self.all_words if len(w) == word_length]
            
            if not subset:
                messagebox.showerror("Error", f"No words found with length {word_length}.\nCheck connection or file.")
                return
            
            self.current_game_words = random.sample(subset, min(len(subset), num_words))

        def switch():
            self.timer_value = timer_value
            self.countdown_value = countdown_value
            # Reset stats
            self.score = 0
            self.current_round = 0
            self.total_rounds = num_words
            self.history = []
            self.clear_frames()
            frame = GameScreen(self.container, self, self.current_game_words, joker)
            frame.grid(row=0, column=0, sticky="nsew")
            
        self.animate_transition(switch)

    def retry_game(self):
        if hasattr(self, 'last_params') and hasattr(self, 'current_game_words'):
            params = self.last_params
            self.start_game(
                word_length=params["word_length"],
                num_words=params["num_words"],
                timer_value=params["timer_value"],
                difficulty=params["difficulty"],
                countdown_value=params["countdown_value"],
                joker=params["joker"],
                specific_words=self.current_game_words
            )

    def show_results(self):
        def switch():
            self.clear_frames()
            frame = ResultScreen(self.container, self)
            frame.grid(row=0, column=0, sticky="nsew")
        self.animate_transition(switch)

    def animate_transition(self, callback):
        self.fade_out(lambda: self.mid_transition(callback))

    def mid_transition(self, callback):
        callback()
        self.update_idletasks() # Ensure everything is drawn before fading in
        self.fade_in()

    def fade_out(self, callback, alpha=1.0):
        if alpha > 0:
            alpha -= 0.1
            if alpha < 0: alpha = 0
            self.attributes("-alpha", alpha)
            self.after(40, lambda: self.fade_out(callback, alpha))
        else:
            callback()

    def fade_in(self, alpha=0.0):
        if alpha < 1.0:
            alpha += 0.1
            if alpha > 1: alpha = 1
            self.attributes("-alpha", alpha)
            self.after(40, lambda: self.fade_in(alpha))
        else:
            self.attributes("-alpha", 1.0)

    def clear_frames(self):
        for widget in self.container.winfo_children():
            widget.destroy()

if __name__ == "__main__":
    app = JumbleApp()
    app.mainloop()
