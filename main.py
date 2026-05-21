import tkinter as tk
import colorsys
import math


class ContinuousWaveMosaic:
    def __init__(self, root):
        self.root = root
        self.root.title("Continuous Wave Mosaic")
        self.root.attributes("-fullscreen", True)
        self.root.configure(bg="#000000")

        self.canvas = tk.Canvas(root, bg="#000000", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)

        # Grid Setup
        self.cols = 24
        self.rows = 14
        self.squares = {}

        # Wave Animation State
        self.phase = 0.0  # Controls the movement/animation of the wave over time
        self.base_hue = 0.0  # Shifting base color palette

        # --- TUNING PARAMETERS ---
        self.wave_speed = 0.05  # Speed of the continuous flow
        self.wave_frequency = 0.4  # How tightly packed the wave crests are (lower = larger waves)

        self.root.bind("<Escape>", lambda e: self.root.destroy())
        self.root.after(100, self.setup_grid)

    def setup_grid(self):
        w = self.canvas.winfo_width()
        h = self.canvas.winfo_height()
        sq_w, sq_h = w / self.cols, h / self.rows

        for r in range(self.rows):
            for c in range(self.cols):
                x1, y1 = c * sq_w, r * sq_h
                x2, y2 = x1 + sq_w, y1 + sq_h

                rect_id = self.canvas.create_rectangle(x1, y1, x2, y2, fill="#000000", outline="#050505")

                self.squares[(r, c)] = {
                    "id": rect_id,
                    "last_color": "#000000"
                }

        self.update_animation()

    def update_animation(self):
        # Constantly advance the wave phase and shift the global color hue
        self.phase += self.wave_speed
        self.base_hue = (self.base_hue + 0.0005) % 1.0

        for (r, c), square in self.squares.items():
            # Calculate the diagonal positioning for this specific tile
            diagonal_index = r + c

            # Use a sine wave to create an endless, rolling value between 0.0 and 1.0
            # This ensures tiles smoothly cycle up and down without ever shutting off completely
            wave_eval = math.sin((diagonal_index * self.wave_frequency) - self.phase)
            brightness = (wave_eval + 1.0) / 2.0  # Map from (-1 to 1) to (0.0 to 1.0)

            # Keep a baseline minimum brightness so the background never goes completely pitch black
            brightness = 0.15 + (brightness * 0.85)

            # Generate an evolving, shifting rainbow dynamic across the screen
            hue = (self.base_hue + (diagonal_index / (self.rows + self.cols))) % 1.0
            r_f, g_f, b_f = colorsys.hsv_to_rgb(hue, 1.0, brightness)

            color_hex = f"#{int(r_f * 255):02x}{int(g_f * 255):02x}{int(b_f * 255):02x}"

            # Only push updates to the UI if the color physically changes
            if square["last_color"] != color_hex:
                self.canvas.itemconfig(square["id"], fill=color_hex)
                square["last_color"] = color_hex

        # Central animation heartbeat (~60 FPS)
        self.root.after(16, self.update_animation)


if __name__ == "__main__":
    root = tk.Tk()
    app = ContinuousWaveMosaic(root)
    root.mainloop()