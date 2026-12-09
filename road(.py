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

    # Redraw map when resized
    canvas.bind("<Configure>", draw_map)

    # Bottom information bar
    controls = tk.Frame(root, bg=BLACK)
    controls.pack(fill="x", padx=40, pady=10)

    tk.Label(
        controls,
        text="● CURRENT LOCATION",
        font=("Arial", 10, "bold"),
        fg=WHITE,
        bg=BLACK
    ).pack(side="left")

    tk.Label(
        controls,
        text="MAP VIEW  •  CITY OVERVIEW",
        font=("Arial", 9),
        fg=GRAY,
        bg=BLACK
    ).pack(side="left", padx=25)

    tk.Button(
        controls,
        text="← BACK TO HOME",
        font=("Arial", 11, "bold"),
        fg=WHITE,
        bg=PANEL2,
        activebackground="#444444",
        bd=0,
        width=18,
        height=2,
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
