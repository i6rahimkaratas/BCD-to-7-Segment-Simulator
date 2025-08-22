import tkinter as tk

ON_COLOR = "#32CD32"
OFF_COLOR = "#003300"
BG_COLOR = "#101010"

SEGMENT_COORDS = {
    'A': (50, 20, 150, 20, 140, 30, 60, 30),
    'B': (150, 25, 160, 35, 160, 125, 150, 135, 140, 125, 140, 35),
    'C': (150, 140, 160, 150, 160, 240, 150, 250, 140, 240, 140, 150),
    'D': (50, 255, 150, 255, 140, 245, 60, 245),
    'E': (40, 140, 50, 150, 50, 240, 40, 250, 30, 240, 30, 150),
    'F': (40, 25, 50, 35, 50, 125, 40, 135, 30, 125, 30, 35),
    'G': (50, 137, 140, 137, 150, 142, 140, 147, 50, 147, 40, 142)
}

NUMBER_MAP = {
    0: ('A', 'B', 'C', 'D', 'E', 'F'),
    1: ('B', 'C'),
    2: ('A', 'B', 'G', 'E', 'D'),
    3: ('A', 'B', 'G', 'C', 'D'),
    4: ('F', 'G', 'B', 'C'),
    5: ('A', 'F', 'G', 'C', 'D'),
    6: ('A', 'F', 'G', 'E', 'C', 'D'),
    7: ('A', 'B', 'C'),
    8: ('A', 'B', 'C', 'D', 'E', 'F', 'G'),
    9: ('A', 'B', 'C', 'D', 'F', 'G'),
}

class BCD_SevenSegmentApp:
    def __init__(self, master):
        self.master = master
        master.title("BCD to 7-Segment Simülatörü")
        master.configure(bg=BG_COLOR)
        master.resizable(False, False)

        self.segment_ids = {}
        self.binary_vars = []

        display_frame = tk.Frame(master, bg=BG_COLOR)
        display_frame.grid(row=0, column=0, padx=20, pady=20)

        controls_frame = tk.Frame(master, bg="#202020", padx=10, pady=10)
        controls_frame.grid(row=0, column=1, padx=20, pady=20, sticky="ns")

        self.canvas = tk.Canvas(display_frame, width=200, height=280, bg=BG_COLOR, highlightthickness=0)
        self.canvas.pack()

        for seg_name, coords in SEGMENT_COORDS.items():
            seg_id = self.canvas.create_polygon(coords, fill=OFF_COLOR, outline=BG_COLOR)
            self.segment_ids[seg_name] = seg_id

        tk.Label(controls_frame, text="İkili Giriş (BCD)", fg="white", bg="#202020", font=("Arial", 14, "bold")).pack(pady=5)

        for i in range(4):
            value = 2**i
            var = tk.BooleanVar()
            var.trace("w", self.update_display)
            self.binary_vars.append(var)

            cb = tk.Checkbutton(controls_frame, text=f"Pin {i} (Değer: {value})", variable=var,
                               bg="#202020", fg="white", selectcolor=BG_COLOR,
                               activebackground="#202020", activeforeground="white",
                               font=("Courier", 12))
            cb.pack(anchor='w', padx=10)

        self.decimal_label = tk.Label(controls_frame, text="Değer: 0", fg="yellow", bg="#202020", font=("Arial", 16, "bold"))
        self.decimal_label.pack(pady=(20, 10))

        clear_button = tk.Button(controls_frame, text="Temizle", command=self.clear_all, font=("Arial", 12))
        clear_button.pack(pady=10, fill='x', padx=10)

        self.update_display()

    def update_display(self, *args):
        decimal_value = 0
        for i, var in enumerate(self.binary_vars):
            if var.get():
                decimal_value += 2**i

        self.decimal_label.config(text=f"Değer: {decimal_value}")

        segments_to_light = ()
        if 0 <= decimal_value <= 9:
            segments_to_light = NUMBER_MAP[decimal_value]

        for seg_name, seg_id in self.segment_ids.items():
            if seg_name in segments_to_light:
                self.canvas.itemconfig(seg_id, fill=ON_COLOR)
            else:
                self.canvas.itemconfig(seg_id, fill=OFF_COLOR)

    def clear_all(self):
        for var in self.binary_vars:
            var.set(False)

if __name__ == "__main__":
    root = tk.Tk()
    app = BCD_SevenSegmentApp(root)
    root.mainloop()
