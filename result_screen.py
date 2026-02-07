import tkinter as tk
from constants import SOFT_BLUE
from game_button import GameButton

class ResultScreen(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.configure(bg=SOFT_BLUE)

        tk.Label(
            self, text="GAME OVER", font=("Helvetica", 56, "bold"), bg=SOFT_BLUE, fg="#333"
        ).pack(pady=(30, 10))

        max_score = (controller.total_rounds * 60) + 60
        score_text = f"Final Score: {controller.score} / {max_score}"
        tk.Label(
            self, text=score_text, font=("Helvetica", 40), bg=SOFT_BLUE, fg="#333"
        ).pack(pady=(0, 20))

        # Results Table
        table_frame = tk.Frame(self, bg=SOFT_BLUE)
        table_frame.pack(pady=10)

        for word, correct in controller.history:
            row = tk.Frame(table_frame, bg=SOFT_BLUE)
            row.pack(fill="x", pady=2)
            
            # Word
            tk.Label(
                row, text=word, font=("Helvetica", 28, "bold"), bg=SOFT_BLUE, fg="#555", width=12, anchor="e"
            ).pack(side="left", padx=10)
            
            # Result Icon/Text
            result_text = "✅ Correct" if correct else "❌ Skipped"
            result_color = "#2E7D32" if correct else "#C62828"
            
            tk.Label(
                row, text=result_text, font=("Helvetica", 28), bg=SOFT_BLUE, fg=result_color, width=10, anchor="w"
            ).pack(side="left", padx=10)

        btn_frame = tk.Frame(self, bg=SOFT_BLUE)
        btn_frame.pack(pady=20)
        
        # Buttons side by side
        GameButton(
            btn_frame, text="Play Again", command=controller.show_title_screen,
            width=280, height=90, bg_color="#4CAF50", hover_color="#66BB6A"
        ).pack(side="left", padx=10)

        GameButton(
            btn_frame, text="Quit", command=controller.quit,
            width=280, height=90, bg_color="#f44336", hover_color="#EF5350"
        ).pack(side="left", padx=10)