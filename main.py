import tkinter as tk
import math
import time
import random

# ───────────────────────────────────────────────
# CONFIGURATION
# ───────────────────────────────────────────────

WIDTH, HEIGHT = 1400, 1400
CENTER_X, CENTER_Y = WIDTH // 2, HEIGHT // 2

amplitude_pixels = 140              # reduced vertical drift range
frequency = 0.6
scale_factor = 1.4e-8               # smaller mapping from meters → pixels
visual_radius = 65                  # much smaller antenna dish

# ───────────────────────────────────────────────

root = tk.Tk()
root.title("Satellite with Laser Terminal + Antenna – Smaller Scale")

canvas = tk.Canvas(root, height=HEIGHT, width=WIDTH, bg="black")
canvas.pack()

bodies = []

start_time = time.time()

def create_stars(num=600):
    for _ in range(num):
        x = random.randint(0, WIDTH)
        y = random.randint(0, HEIGHT)
        size = random.randint(1, 4)
        canvas.create_oval(x, y, x + size, y + size, fill="white", tags="stars")

class Body:
    def __init__(self, name, mass, color, x_m, y_m, vx, vy, is_sat=False):
        self.name = name
        self.mass = mass
        self.color = color
        self.x = x_m
        self.y = y_m
        self.vx = vx
        self.vy = vy
        self.is_sat = is_sat
        self.items = []
        self.label = None
        self.create()

    def create(self):
        px = self.x * scale_factor + CENTER_X
        py = self.y * scale_factor + CENTER_Y

        if self.is_sat:
            sat_size = 160                  # ← much smaller main body
            sat = canvas.create_rectangle(
                px - sat_size//2, py - sat_size//2,
                px + sat_size//2, py + sat_size//2,
                fill="#86868a", outline="#a0a0a8", width=4
            )
            self.items.append(sat)

            # Vertical post
            post_w = 10
            post_h = 20
            post_x = px + 32
            post_y = py - sat_size//2 - post_h//2
            post = canvas.create_rectangle(
                post_x - post_w//2, post_y - post_h//2,
                post_x + post_w//2, post_y + post_h//2,
                fill="#888888", outline="#bbbbbb", width=2
            )
            self.items.append(post)

            # Horizontal crossbar
            cross_w = 54
            cross_h = 12
            cross_x = post_x
            cross_y = post_y - post_h//2 - cross_h//2
            cross = canvas.create_rectangle(
                cross_x - cross_w//2, cross_y - cross_h//2,
                cross_x + cross_w//2, cross_y + cross_h//2,
                fill="#666666", outline="#999999", width=2
            )
            self.items.append(cross)

            # Two mini rectangles
            mini_w = 8
            mini_h = 14
            mini_y = cross_y - 10
            mini_left = canvas.create_rectangle(
                cross_x - 20, mini_y - mini_h//2,
                cross_x - 20 + mini_w, mini_y + mini_h//2,
                fill="#777777", outline="#aaaaaa", width=1
            )
            self.items.append(mini_left)
            mini_right = canvas.create_rectangle(
                cross_x + 20 - mini_w, mini_y - mini_h//2,
                cross_x + 20, mini_y + mini_h//2,
                fill="#777777", outline="#aaaaaa", width=1
            )
            self.items.append(mini_right)

            # Laser terminal housing
            housing_w = 60
            housing_h = 36
            housing_x = post_x
            housing_y = mini_y - mini_h//2 - housing_h//2 - 2
            housing = canvas.create_rectangle(
                housing_x - housing_w//2, housing_y - housing_h//2,
                housing_x + housing_w//2, housing_y + housing_h//2,
                fill="#5a7899", outline="#a0c0d8", width=3
            )
            self.items.append(housing)

            inner = canvas.create_rectangle(
                housing_x - housing_w//2 + 6, housing_y - housing_h//2 + 6,
                housing_x + housing_w//2 - 6, housing_y + housing_h//2 - 6,
                fill="#3a5879", outline=""
            )
            self.items.append(inner)

            # Barrel / laser tube
            barrel_length = 92
            barrel_height = 30
            barrel_radius = 15
            barrel_x_start = housing_x + housing_w//2 - 8
            barrel_y = housing_y

            barrel_rect = canvas.create_rectangle(
                barrel_x_start + barrel_radius, barrel_y - barrel_height//2,
                barrel_x_start + barrel_length - barrel_radius, barrel_y + barrel_height//2,
                fill="#6a8aaa", outline="#98b0d0", width=3
            )
            self.items.append(barrel_rect)

            left_cap = canvas.create_oval(
                barrel_x_start, barrel_y - barrel_height//2,
                barrel_x_start + 2*barrel_radius, barrel_y + barrel_height//2,
                fill="#6a8aaa", outline="#98b0d0", width=3
            )
            self.items.append(left_cap)

            right_cap = canvas.create_oval(
                barrel_x_start + barrel_length - 2*barrel_radius, barrel_y - barrel_height//2,
                barrel_x_start + barrel_length, barrel_y + barrel_height//2,
                fill="#6a8aaa", outline="#98b0d0", width=3
            )
            self.items.append(right_cap)

            opening_diam = 20
            opening = canvas.create_oval(
                barrel_x_start + barrel_length - opening_diam - 4,
                barrel_y - opening_diam//2,
                barrel_x_start + barrel_length - 4,
                barrel_y + opening_diam//2,
                fill="#1a1a33", outline="#404060", width=1
            )
            self.items.append(opening)

            self.label = canvas.create_text(
                px, py + sat_size//2 + 28,
                text="Satellite + Laser Terminal",
                fill="lightgray", font=("Arial", 14, "bold")
            )
            self.items.append(self.label)

        else:
            # Antenna dish – smaller
            dish = canvas.create_oval(
                px - visual_radius, py - visual_radius,
                px + visual_radius, py + visual_radius,
                fill="#666666", outline="#999999", width=5
            )
            self.items.append(dish)

            self.label = canvas.create_text(
                px, py - visual_radius - 35,
                text="Antenna",
                fill="white", font=("Arial", 13, "bold")
            )
            self.items.append(self.label)

    def update(self, sim_time):
        y_offset = amplitude_pixels * math.sin(frequency * 2 * math.pi * sim_time)
        px = self.x * scale_factor + CENTER_X
        py = self.y * scale_factor + CENTER_Y + y_offset

        if self.is_sat:
            sat_size = 160
            canvas.coords(self.items[0],
                          px - sat_size//2, py - sat_size//2,
                          px + sat_size//2, py + sat_size//2)

            post_x = px + 32
            post_y = py - sat_size//2 - 10

            canvas.coords(self.items[1],
                          post_x - 5, post_y - 10,
                          post_x + 5, post_y + 10)

            cross_y = post_y - 10 - 6
            canvas.coords(self.items[2],
                          post_x - 27, cross_y - 6,
                          post_x + 27, cross_y + 6)

            mini_y = cross_y - 10
            canvas.coords(self.items[3],
                          post_x - 20, mini_y - 7,
                          post_x - 20 + 8, mini_y + 7)
            canvas.coords(self.items[4],
                          post_x + 20 - 8, mini_y - 7,
                          post_x + 20, mini_y + 7)

            housing_y = mini_y - 7 - 18 - 2
            housing_x = post_x
            canvas.coords(self.items[5],
                          housing_x - 30, housing_y - 18,
                          housing_x + 30, housing_y + 18)
            canvas.coords(self.items[6],
                          housing_x - 24, housing_y - 12,
                          housing_x + 24, housing_y + 12)

            barrel_x_start = housing_x + 30 - 8
            barrel_y = housing_y
            barrel_radius = 15
            barrel_length = 92
            barrel_height = 30

            canvas.coords(self.items[7],
                          barrel_x_start + barrel_radius, barrel_y - barrel_height//2,
                          barrel_x_start + barrel_length - barrel_radius, barrel_y + barrel_height//2)
            canvas.coords(self.items[8],
                          barrel_x_start, barrel_y - barrel_height//2,
                          barrel_x_start + 2*barrel_radius, barrel_y + barrel_height//2)
            canvas.coords(self.items[9],
                          barrel_x_start + barrel_length - 2*barrel_radius, barrel_y - barrel_height//2,
                          barrel_x_start + barrel_length, barrel_y + barrel_height//2)
            canvas.coords(self.items[10],
                          barrel_x_start + barrel_length - 20 - 4,
                          barrel_y - 10,
                          barrel_x_start + barrel_length - 4,
                          barrel_y + 10)

            canvas.coords(self.items[11], px, py + sat_size//2 + 28)

        else:
            canvas.coords(self.items[0],
                          px - visual_radius, py - visual_radius,
                          px + visual_radius, py + visual_radius)
            canvas.coords(self.items[1], px, py - visual_radius - 35)

        for item in self.items:
            canvas.tag_raise(item)

def simulate():
    sim_time = time.time() - start_time

    for body in bodies:
        if not body.is_sat:
            dx = 0 - body.x
            dist = abs(dx) + 1e6
            force = 1e-6 / dist
            body.vx += force * dx * 50000000
            body.x += body.vx * 0.000001

    for body in bodies:
        body.update(sim_time)

    root.after(16, simulate)

# ───────────────────────────────────────────────

create_stars(600)

bodies.append(Body("Satellite", 5e24, "dark gray", 0, 0, 0, 0, is_sat=True))
bodies.append(Body("Antenna", 2e16, "#555555", 4.5e7, 0, 1e-40, 0, False))

simulate()
root.mainloop()