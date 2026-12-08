import tkinter as tk
from datetime import datetime
import math

# =====================================
# CAR INFOTAINMENT SYSTEM
# =====================================

root = tk.Tk()
root.title("Luxury Car Infotainment")
root.attributes("-fullscreen", True)
root.configure(bg="#080808")

# Color palette
BLACK = "#080808"
PANEL = "#141414"
PANEL2 = "#1D1D1D"
WHITE = "#FFFFFF"
SILVER = "#AAAAAA"
GRAY = "#666666"
DARK_GRAY = "#303030"
YELLOW = "#FFD700"

current_screen = "startup"
selected_song_label = None

# =====================================
# HELPER FUNCTIONS
# =====================================

def clear_screen():
    for widget in root.winfo_children():
        widget.destroy()


def make_label(parent, text, size, color=WHITE, weight="normal"):
    return tk.Label(
        parent, text=text,
        font=("Arial", size, weight),
        fg=color, bg=BLACK
    )


def make_button(parent, text, command, width=20):
    return tk.Button(
        parent, text=text, command=command,
        font=("Arial", 14, "bold"),
        fg=WHITE, bg=PANEL2,
        activebackground="#444444",
        activeforeground=WHITE,
        bd=0, relief="flat",
        width=width, height=2,
        cursor="hand2"
    )


# =====================================
# TOP NAVIGATION BAR
# =====================================

def create_header():

    header = tk.Frame(root, bg=BLACK)
    header.pack(fill="x", padx=45, pady=20)

    tk.Label(
        header,
        text="◉  MOTOR SYSTEM",
        font=("Arial", 15, "bold"),
        fg=WHITE, bg=BLACK
    ).pack(side="left")

    tk.Label(
        header,
        text="PERSONAL INFOTAINMENT",
        font=("Arial", 10),
        fg=GRAY, bg=BLACK
    ).pack(side="right")

    tk.Frame(
        root, bg=DARK_GRAY, height=1
    ).pack(fill="x", padx=45)


# =====================================
# STARTUP ANIMATION
# =====================================

def startup_screen():

    global current_screen
    current_screen = "startup"

    clear_screen()
    root.configure(bg=BLACK)
    create_header()

    center = tk.Frame(root, bg=BLACK)
    center.place(relx=0.5, rely=0.5, anchor="center")

    tk.Label(
        center, text="◉",
        font=("Arial", 75),
        fg=WHITE, bg=BLACK
    ).pack()

    tk.Label(
        center,
        text="INITIALIZING SYSTEM",
        font=("Arial", 20, "bold"),
        fg=WHITE, bg=BLACK
    ).pack(pady=15)

    tk.Label(
        center, text="PLEASE WAIT",
        font=("Arial", 10),
        fg=GRAY, bg=BLACK
    ).pack(pady=5)

    bar_bg = tk.Frame(
        center, bg=DARK_GRAY,
        width=350, height=4
    )
    bar_bg.pack(pady=25)

    bar = tk.Frame(
        bar_bg, bg=WHITE,
        width=0, height=4
    )
    bar.place(x=0, y=0)

    tk.Label(
        center,
        text="PUT YOUR SEATBELT ON",
        font=("Arial", 13, "bold"),
        fg=YELLOW, bg=BLACK
    ).pack(pady=15)

    progress = 0

    def animate():
        nonlocal progress

        progress += 1
        bar.config(width=int(progress * 3.5))

        if progress < 100:
            root.after(50, animate)
        else:
            welcome_screen()

    root.after(500, animate)


# =====================================
# WELCOME SCREEN / MAIN MENU
# =====================================

def welcome_screen():

    global current_screen
    current_screen = "home"

    clear_screen()
    root.configure(bg=BLACK)
    create_header()

    main = tk.Frame(root, bg=BLACK)
    main.place(relx=0.5, rely=0.48, anchor="center")

    tk.Label(
        main, text="WELCOME ABOARD",
        font=("Arial", 38, "bold"),
        fg=WHITE, bg=BLACK
    ).pack(pady=12)

    tk.Label(
        main,
        text="YOUR JOURNEY BEGINS HERE",
        font=("Arial", 11),
        fg=SILVER, bg=BLACK
    ).pack(pady=5)

    tk.Frame(
        main, bg=GRAY,
        width=100, height=1
    ).pack(pady=20)

    # LIVE CLOCK

    clock = tk.Label(
        main, text="",
        font=("Arial", 42, "bold"),
        fg=WHITE, bg=BLACK
    )
    clock.pack(pady=5)

    date = tk.Label(
        main, text="",
        font=("Arial", 13),
        fg=SILVER, bg=BLACK
    )
    date.pack(pady=5)

    # =================================
    # FUEL AND MPG DISPLAY
    # =================================

    FUEL_LEVEL = 68
    AVERAGE_MPG = 0

    fuel_panel = tk.Frame(
        main,
        bg=PANEL,
        width=340,
        height=104
    )
    fuel_panel.pack(pady=(14, 4))
    fuel_panel.pack_propagate(False)

    # Fuel heading

    fuel_top = tk.Frame(fuel_panel, bg=PANEL)
    fuel_top.pack(fill="x", padx=14, pady=(9, 3))

    tk.Label(
        fuel_top,
        text="⛽  FUEL LEVEL",
        font=("Arial", 10, "bold"),
        fg=WHITE, bg=PANEL
    ).pack(side="left")

    tk.Label(
        fuel_top,
        text=f"{FUEL_LEVEL}%",
        font=("Arial", 11, "bold"),
        fg=WHITE, bg=PANEL
    ).pack(side="right")

    # Fuel progress bar

    fuel_bar_bg = tk.Canvas(
        fuel_panel,
        width=310,
        height=12,
        bg=DARK_GRAY,
        highlightthickness=0
    )
    fuel_bar_bg.pack(padx=14, pady=(2, 8))

    fuel_bar_bg.create_rectangle(
        0, 0,
        310 * max(0, min(FUEL_LEVEL, 100)) / 100,
        12,
        fill=YELLOW if FUEL_LEVEL <= 20 else WHITE,
        outline=""
    )

    # Average gas mileage

    mileage_row = tk.Frame(
        fuel_panel,
        bg=PANEL
    )
    mileage_row.pack(
        fill="x",
        padx=14,
        pady=(0, 7)
    )

    tk.Label(
        mileage_row,
        text="AVERAGE GAS MILEAGE",
        font=("Arial", 9, "bold"),
        fg=SILVER,
        bg=PANEL
    ).pack(side="left")

    tk.Label(
        mileage_row,
        text=f"{AVERAGE_MPG} MPG",
        font=("Arial", 10, "bold"),
        fg=WHITE,
        bg=PANEL
    ).pack(side="right")

    # =================================
    # UPDATE CLOCK
    # =================================

    def update_time():

        if current_screen != "home":
            return

        now = datetime.now()

        clock.config(
            text=now.strftime("%I:%M:%S %p")
        )

        date.config(
            text=now.strftime("%A, %B %d, %Y")
        )

        root.after(1000, update_time)

    update_time()

    # MUSIC BUTTON

    music_button = tk.Button(
        main,
        text="♫    OPEN MUSIC    →",
        font=("Arial", 15, "bold"),
        fg=BLACK, bg=WHITE,
        activebackground=SILVER,
        activeforeground=BLACK,
        width=23, height=2,
        bd=0, cursor="hand2",
        command=music_screen
    )
    music_button.pack(pady=(25, 8))

    # NAVIGATION BUTTON

    navigation_button = tk.Button(
        main,
        text="⌖    OPEN NAVIGATION    →",
        font=("Arial", 15, "bold"),
        fg=WHITE, bg=PANEL2,
        activebackground="#444444",
        activeforeground=WHITE,
        width=23, height=2,
        bd=0, cursor="hand2",
        command=navigation_screen
    )
    navigation_button.pack(pady=8)

    # FOOTER

    footer = tk.Frame(root, bg=BLACK)
    footer.pack(
        side="bottom",
        fill="x",
        padx=45,
        pady=20
    )

    tk.Frame(
        footer, bg=DARK_GRAY,
        height=1
    ).pack(fill="x", pady=10)

    tk.Label(
        footer,
        text="LUXURY INFOTAINMENT  •  VERSION 1.0",
        font=("Arial", 9),
        fg=GRAY, bg=BLACK
    ).pack(side="left")

    tk.Label(
        footer,
        text="DESIGNED FOR THE JOURNEY",
        font=("Arial", 9),
        fg=GRAY, bg=BLACK
    ).pack(side="right")


# =====================================
# MUSIC MENU
# =====================================

def music_screen():

    global current_screen
    global selected_song_label

    current_screen = "music"

    clear_screen()
    root.configure(bg=BLACK)
    create_header()

    tk.Label(
        root, text="MUSIC LIBRARY",
        font=("Arial", 34, "bold"),
        fg=WHITE, bg=BLACK
    ).pack(pady=(35, 5))

    tk.Label(
        root,
        text="CHOOSE YOUR SOUNDTRACK",
        font=("Arial", 11),
        fg=SILVER, bg=BLACK
    ).pack(pady=5)

    tk.Frame(
        root, bg=GRAY,
        width=100, height=1
    ).pack(pady=20)

    songs = [
        "Midnight Drive",
        "Open Road",
        "Night Lights",
        "Highway Dreams"
    ]

    song_frame = tk.Frame(root, bg=BLACK)
    song_frame.pack(pady=5)

    for i, song in enumerate(songs):

        row = tk.Frame(
            song_frame,
            bg=PANEL,
            width=420,
            height=65
        )
        row.pack(pady=7)
        row.pack_propagate(False)

        tk.Label(
            row,
            text=f"0{i + 1}",
            font=("Arial", 12),
            fg=GRAY, bg=PANEL
        ).pack(side="left", padx=18)

        tk.Label(
            row,
            text=song,
            font=("Arial", 14, "bold"),
            fg=WHITE, bg=PANEL
        ).pack(side="left", padx=8)

        tk.Button(
            row,
            text="SELECT",
            font=("Arial", 10, "bold"),
            fg=BLACK, bg=WHITE,
            activebackground=SILVER,
            bd=0, cursor="hand2",
            command=lambda s=song: select_song(s)
        ).pack(side="right", padx=15, ipadx=10)

    selected_song_label = tk.Label(
        root,
        text="NO TRACK SELECTED",
        font=("Arial", 12, "bold"),
        fg=SILVER, bg=BLACK
    )
    selected_song_label.pack(pady=20)

    make_button(
        root,
        "←  BACK TO HOME",
        welcome_screen
    ).pack(pady=5)

    tk.Label(
        root,
        text="MUSIC LIBRARY  •  PERSONAL AUDIO",
        font=("Arial", 9),
        fg=GRAY, bg=BLACK
    ).pack(side="bottom", pady=15)


# =====================================
# SONG SELECTION
# =====================================

def select_song(song):

    selected_song_label.config(
        text="NOW SELECTED: " + song
    )

    print("Selected song:", song)


# =====================================
# NAVIGATION SCREEN
# GTA STYLE DARK MAP
# =====================================

def navigation_screen():

    global current_screen
    current_screen = "navigation"

    clear_screen()
    root.configure(bg=BLACK)
    create_header()

    tk.Label(
        root,
        text="NAVIGATION",
        font=("Arial", 27, "bold"),
        fg=WHITE, bg=BLACK
    ).pack(pady=(10, 2))

    tk.Label(
        root,
        text="CITY MAP  •  LOCATION OVERVIEW",
        font=("Arial", 10),
        fg=SILVER, bg=BLACK
    ).pack(pady=5)

    map_frame = tk.Frame(root, bg=BLACK)
    map_frame.pack(
        fill="both",
        expand=True,
        padx=35,
        pady=10
    )

    canvas = tk.Canvas(
        map_frame,
        bg="#19191B",
        highlightthickness=0
    )
    canvas.pack(fill="both", expand=True)

    def draw_map(event=None):

        canvas.delete("all")

        w = canvas.winfo_width()
        h = canvas.winfo_height()

        if w < 100 or h < 100:
            return

        def point(x, y):
            return x * w, y * h

        def polygon(coords, fill, outline=""):

            points = []

            for x, y in coords:
                px, py = point(x, y)
                points.extend([px, py])

            canvas.create_polygon(
                *points,
                fill=fill,
                outline=outline
            )

        def road(coords, width, color):

            points = []

            for x, y in coords:
                px, py = point(x, y)
                points.extend([px, py])

            canvas.create_line(
                *points,
                fill=color,
                width=width,
                smooth=True,
                capstyle=tk.ROUND,
                joinstyle=tk.ROUND
            )

        # BACKGROUND

        canvas.create_rectangle(
            0, 0, w, h,
            fill="#19191B",
            outline=""
        )

        # LARGE PARK

        polygon(
            [
                (0.00, 0.00),
                (0.35, 0.00),
                (0.42, 0.18),
                (0.49, 0.37),
                (0.36, 0.52),
                (0.13, 0.43),
                (0.00, 0.36)
            ],
            "#111113"
        )

        # PARK DETAILS

        for x, y in [
            (0.08, 0.13),
            (0.19, 0.23),
            (0.29, 0.12),
            (0.35, 0.30),
            (0.15, 0.34),
            (0.27, 0.40)
        ]:

            px, py = point(x, y)

            canvas.create_oval(
                px-7, py-5,
                px+7, py+5,
                fill="#29292C",
                outline=""
            )

        # CITY BLOCKS

        blocks = [
            (0.38, 0.02, 0.47, 0.13),
            (0.50, 0.02, 0.60, 0.14),
            (0.64, 0.02, 0.73, 0.14),
            (0.77, 0.02, 0.99, 0.14),

            (0.02, 0.44, 0.13, 0.56),
            (0.15, 0.46, 0.28, 0.58),
            (0.31, 0.42, 0.43, 0.52),
            (0.55, 0.31, 0.67, 0.46),
            (0.76, 0.25, 0.94, 0.39),

            (0.03, 0.61, 0.16, 0.75),
            (0.20, 0.61, 0.34, 0.76),
            (0.39, 0.57, 0.53, 0.73),
            (0.58, 0.54, 0.71, 0.73),
            (0.78, 0.46, 0.96, 0.62),

            (0.04, 0.78, 0.19, 0.96),
            (0.24, 0.80, 0.38, 0.95),
            (0.45, 0.78, 0.60, 0.94),
            (0.68, 0.77, 0.83, 0.92),
            (0.88, 0.76, 0.99, 0.93)
        ]

        for x1, y1, x2, y2 in blocks:

            x1p, y1p = point(x1, y1)
            x2p, y2p = point(x2, y2)

            canvas.create_rectangle(
                x1p, y1p,
                x2p, y2p,
                fill="#242427",
                outline="#39393D",
                width=2
            )

        # BUILDINGS

        building_color = "#303034"
        building_edge = "#444448"

        buildings = [
            (0.39, 0.04, 0.44, 0.09),
            (0.51, 0.04, 0.55, 0.09),
            (0.57, 0.06, 0.61, 0.11),
            (0.66, 0.04, 0.70, 0.11),
            (0.80, 0.04, 0.87, 0.09),
            (0.89, 0.05, 0.96, 0.10),

            (0.03, 0.47, 0.09, 0.52),
            (0.17, 0.48, 0.23, 0.53),
            (0.32, 0.44, 0.38, 0.49),
            (0.56, 0.34, 0.62, 0.41),
            (0.79, 0.28, 0.87, 0.34),

            (0.04, 0.64, 0.10, 0.70),
            (0.11, 0.65, 0.14, 0.72),
            (0.22, 0.64, 0.29, 0.70),
            (0.41, 0.60, 0.48, 0.68),
            (0.60, 0.57, 0.67, 0.65),
            (0.80, 0.49, 0.87, 0.56),

            (0.06, 0.81, 0.13, 0.87),
            (0.26, 0.83, 0.33, 0.90),
            (0.47, 0.81, 0.54, 0.87),
            (0.71, 0.80, 0.78, 0.87),
            (0.90, 0.79, 0.96, 0.87)
        ]

        for x1, y1, x2, y2 in buildings:

            x1p, y1p = point(x1, y1)
            x2p, y2p = point(x2, y2)

            canvas.create_rectangle(
                x1p, y1p,
                x2p, y2p,
                fill=building_color,
                outline=building_edge,
                width=2
            )

        # SMALL BUILDING DETAILS

        for x, y in [
            (0.53, 0.12),
            (0.68, 0.12),
            (0.83, 0.12),
            (0.92, 0.12),
            (0.07, 0.72),
            (0.28, 0.73),
            (0.49, 0.71),
            (0.64, 0.70),
            (0.84, 0.60),
            (0.14, 0.91),
            (0.35, 0.92),
            (0.56, 0.91)
        ]:

            px, py = point(x, y)

            canvas.create_rectangle(
                px-10, py-6,
                px+10, py+6,
                fill="#39393D",
                outline="#4A4A4E"
            )

        # LOCAL STREETS

        local_roads = "#66666A"

        for x in [0.12, 0.29, 0.48, 0.69, 0.87]:

            road(
                [
                    (x, 0.00),
                    (x+0.01, 0.18),
                    (x-0.01, 0.35),
                    (x, 0.55),
                    (x+0.01, 0.78),
                    (x, 1.00)
                ],
                9,
                local_roads
            )

        for y in [0.17, 0.39, 0.57, 0.76]:

            road(
                [
                    (0.00, y),
                    (0.20, y+0.01),
                    (0.40, y-0.01),
                    (0.62, y),
                    (0.80, y+0.01),
                    (1.00, y)
                ],
                9,
                local_roads
            )

        # MAIN DIAGONAL ROADS

        main_road = "#88888C"

        road(
            [
                (-0.05, 0.30),
                (0.15, 0.36),
                (0.32, 0.43),
                (0.52, 0.50),
                (0.76, 0.57),
                (1.05, 0.62)
            ],
            31,
            main_road
        )

        road(
            [
                (0.34, -0.05),
                (0.40, 0.17),
                (0.47, 0.34),
                (0.54, 0.53),
                (0.66, 0.72),
                (0.76, 1.05)
            ],
            24,
            main_road
        )

        road(
            [
                (-0.05, 0.64),
                (0.16, 0.54),
                (0.34, 0.48),
                (0.53, 0.37),
                (0.73, 0.28),
                (1.05, 0.21)
            ],
            17,
            "#77777B"
        )

        # HIGHWAY

        highway = "#77777B"

        for y in [0.83, 0.87, 0.91, 0.95]:

            road(
                [
                    (0.00, y),
                    (0.22, y-0.02),
                    (0.45, y-0.07),
                    (0.68, y-0.08),
                    (0.88, y-0.06),
                    (1.00, y-0.05)
                ],
                7,
                highway
            )

        # HIGHWAY EXIT RAMP

        road(
            [
                (0.86, 1.00),
                (0.85, 0.90),
                (0.83, 0.81),
                (0.77, 0.74),
                (0.69, 0.70)
            ],
            10,
            highway
        )

        # ADDITIONAL CURVED ROADS

        road(
            [
                (0.40, 0.20),
                (0.45, 0.24),
                (0.52, 0.23),
                (0.59, 0.19),
                (0.66, 0.20)
            ],
            8,
            "#77777B"
        )

        road(
            [
                (0.55, 0.32),
                (0.61, 0.27),
                (0.70, 0.25),
                (0.79, 0.28),
                (0.86, 0.35)
            ],
            9,
            "#77777B"
        )

        road(
            [
                (0.15, 0.49),
                (0.19, 0.43),
                (0.25, 0.39),
                (0.31, 0.40),
                (0.36, 0.45)
            ],
            8,
            "#77777B"
        )

        # CENTRAL LOCATION CROSSHAIR

        center_x = w * 0.50
        center_y = h * 0.50

        canvas.create_line(
            center_x, 0,
            center_x, h,
            fill="#999999",
            width=1
        )

        canvas.create_line(
            0, center_y,
            w, center_y,
            fill="#999999",
            width=1
        )

        # LOCATION PIN

        pin_x = center_x
        pin_y = center_y

        canvas.create_oval(
            pin_x - 12,
            pin_y - 12,
            pin_x + 12,
            pin_y + 12,
            fill="#080808",
            outline=WHITE,
            width=3
        )

        canvas.create_polygon(
            pin_x - 9, pin_y + 5,
            pin_x + 9, pin_y + 5,
            pin_x, pin_y + 25,
            fill="#080808",
            outline=WHITE,
            width=2
        )

        canvas.create_oval(
            pin_x - 4,
            pin_y - 4,
            pin_x + 4,
            pin_y + 4,
            fill=WHITE,
            outline=WHITE
        )

    # REDRAW MAP WHEN RESIZED

    canvas.bind("<Configure>", draw_map)

    # BOTTOM INFORMATION BAR

    controls = tk.Frame(root, bg=BLACK)
    controls.pack(fill="x", padx=40, pady=10)

    tk.Label(
        controls,
        text="● CURRENT LOCATION",
        font=("Arial", 10, "bold"),
        fg=WHITE, bg=BLACK
    ).pack(side="left")

    tk.Label(
        controls,
        text="MAP VIEW  •  CITY OVERVIEW",
        font=("Arial", 9),
        fg=GRAY, bg=BLACK
    ).pack(side="left", padx=25)

    tk.Button(
        controls,
        text="← BACK TO HOME",
        font=("Arial", 11, "bold"),
        fg=WHITE, bg=PANEL2,
        activebackground="#444444",
        bd=0,
        width=18, height=2,
        cursor="hand2",
        command=welcome_screen
    ).pack(side="right")


# =====================================
# KEYBOARD CONTROLS
# =====================================

def exit_fullscreen(event):
    root.attributes("-fullscreen", False)


root.bind("<Escape>", exit_fullscreen)


# =====================================
# START APPLICATION
# =====================================

startup_screen()
root.mainloop()