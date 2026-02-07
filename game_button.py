import tkinter as tk

class GameButton(tk.Canvas):
    def __init__(self, parent, text, command, width=160, height=50, 
                 bg_color="#4CAF50", hover_color="#66BB6A", text_color="black", font_size=28):
        super().__init__(parent, width=width, height=height, bg=parent.cget("bg"), highlightthickness=0)
        self.command = command
        self.original_command = command
        self.bg_color = bg_color
        self.hover_color = hover_color
        
        # Draw button rectangle
        self.rect = self.create_rectangle(3, 3, width-3, height-3, fill=bg_color, outline="black", width=2)
        self.text = self.create_text(width/2, height/2, text=text, fill=text_color, font=("Helvetica", font_size, "bold"))
        
        self.bind("<Enter>", self.on_enter)
        self.bind("<Leave>", self.on_leave)
        self.bind("<Button-1>", self.on_click)
        
    def on_enter(self, e):
        self.itemconfig(self.rect, fill=self.hover_color)
        self.config(cursor="hand2")
        
    def on_leave(self, e):
        self.itemconfig(self.rect, fill=self.bg_color)
        self.config(cursor="")
        
    def on_click(self, e):
        if self.command:
            self.command()
            
    def disable(self):
        self.command = None
        self.itemconfig(self.rect, fill="#B0BEC5") # Grey
        self.itemconfig(self.text, fill="#78909C")
        self.unbind("<Enter>")
        self.unbind("<Leave>")
        self.unbind("<Button-1>")
        self.config(cursor="")

    def enable(self):
        self.command = self.original_command
        self.itemconfig(self.rect, fill=self.bg_color)
        self.itemconfig(self.text, fill="black")
        self.bind("<Enter>", self.on_enter)
        self.bind("<Leave>", self.on_leave)
        self.bind("<Button-1>", self.on_click)