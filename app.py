import tkinter as tk
from tkinter import ttk, messagebox


ACTIVITY_LEVELS = {
    "Sedentary (little or no exercise)": 1.2,
    "Light (1-3 days/week)": 1.375,
    "Moderate (3-5 days/week)": 1.55,
    "Very active (6-7 days/week)": 1.725,
    "Extra active (very hard exercise/physical job)": 1.9,
}


def calculate_calories(age, sex, height_cm, weight_kg, activity_factor):
    """Return BMR and estimated TDEE using the Mifflin-St Jeor equation."""
    if sex == "Male":
        bmr = (10 * weight_kg) + (6.25 * height_cm) - (5 * age) + 5
    else:
        bmr = (10 * weight_kg) + (6.25 * height_cm) - (5 * age) - 161

    tdee = bmr * activity_factor
    return round(bmr), round(tdee)


class CalorieCalculator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Daily Calorie Calculator")
        self.geometry("600x690")
        self.minsize(540, 650)
        self.configure(bg="#F3F6FA")

        self._configure_style()
        self._build_ui()

    def _configure_style(self):
        style = ttk.Style(self)
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        style.configure(
            "TCombobox",
            fieldbackground="white",
            background="white",
            padding=7
        )
        style.configure(
            "Primary.TButton",
            font=("Segoe UI", 10, "bold"),
            padding=(14, 10),
            background="#16A89E",
            foreground="white"
        )
        style.map(
            "Primary.TButton",
            background=[("active", "#11877F"), ("pressed", "#0E716B")]
        )
        style.configure(
            "Secondary.TButton",
            font=("Segoe UI", 10),
            padding=(14, 10)
        )

    def _build_ui(self):
        header = tk.Frame(self, bg="#101B32", padx=22, pady=9)
        header.pack(fill="x")

        tk.Label(
            header,
            text="DAILY CALORIE CALCULATOR",
            font=("Segoe UI", 10, "bold"),
            fg="#8CE1D5",
            bg="#101B32"
        ).pack(anchor="w")

        tk.Label(
            header,
            text="Understand your daily energy needs",
            font=("Segoe UI", 16, "bold"),
            fg="white",
            bg="#101B32"
        ).pack(anchor="w", pady=(7, 3))

        tk.Label(
            header,
            text="A simple estimate based on your personal details and activity.",
            font=("Segoe UI", 9),
            fg="#D7E0EC",
            bg="#101B32"
        ).pack(anchor="w")

        form = tk.Frame(self, bg="white", padx=22, pady=9,
                        highlightthickness=1, highlightbackground="#DFE7F0")
        form.pack(fill="x", padx=24, pady=20)

        self.age_var = tk.StringVar()
        self.sex_var = tk.StringVar(value="Male")
        self.height_var = tk.StringVar()
        self.weight_var = tk.StringVar()
        self.activity_var = tk.StringVar(
            value="Moderate (3-5 days/week)"
        )

        self._add_entry(form, "Age (years)", self.age_var, 0)
        self._add_combo(form, "Sex used for equation", self.sex_var,
                        ["Male", "Female"], 1)
        self._add_entry(form, "Height (cm)", self.height_var, 2)
        self._add_entry(form, "Weight (kg)", self.weight_var, 3)
        self._add_combo(form, "Activity level", self.activity_var,
                        list(ACTIVITY_LEVELS.keys()), 4)

        buttons = tk.Frame(form, bg="white")
        buttons.grid(row=5, column=0, columnspan=2, sticky="ew", pady=(12, 0))
        buttons.columnconfigure((0, 1), weight=1)

        ttk.Button(
            buttons, text="Calculate", style="Primary.TButton",
            command=self.calculate
        ).grid(row=0, column=0, sticky="ew", padx=(0, 6))

        ttk.Button(
            buttons, text="Reset", style="Secondary.TButton",
            command=self.reset
        ).grid(row=0, column=1, sticky="ew", padx=(6, 0))

        result = tk.Frame(self, bg="#E8F5F3", padx=20, pady=12)
        result.pack(fill="both", expand=True, padx=24, pady=(0, 16))

        tk.Label(
            result, text="YOUR ESTIMATED RESULTS",
            font=("Segoe UI", 9, "bold"), fg="#087C74", bg="#E8F5F3"
        ).pack(anchor="w")

        self.bmr_label = tk.Label(
            result, text="BMR: — kcal/day",
            font=("Segoe UI", 12), fg="#17243A", bg="#E8F5F3"
        )
        self.bmr_label.pack(anchor="w", pady=(4, 2))

        self.tdee_label = tk.Label(
            result, text="Maintenance: — kcal/day",
            font=("Segoe UI", 16, "bold"), fg="#101B32", bg="#E8F5F3"
        )
        self.tdee_label.pack(anchor="w", pady=(0, 4))

        self.loss_label = tk.Label(
            result, text="Weight-loss estimate: — kcal/day",
            font=("Segoe UI", 11), fg="#17243A", bg="#E8F5F3"
        )
        self.loss_label.pack(anchor="w", pady=1)

        self.gain_label = tk.Label(
            result, text="Weight-gain estimate: — kcal/day",
            font=("Segoe UI", 11), fg="#17243A", bg="#E8F5F3"
        )
        self.gain_label.pack(anchor="w", pady=1)

        tk.Label(
            self,
            text=("Estimates only. This tool is intended for adults and is not "
                  "medical advice. Individual needs vary."),
            font=("Segoe UI", 8),
            fg="#64748B",
            bg="#F3F6FA",
            wraplength=540,
            justify="center"
        ).pack(padx=20, pady=(0, 3))

    def _add_entry(self, parent, label, variable, row):
        tk.Label(
            parent, text=label, font=("Segoe UI", 10, "bold"),
            fg="#25344D", bg="white"
        ).grid(row=row, column=0, sticky="w", pady=1)

        entry = ttk.Entry(parent, textvariable=variable, font=("Segoe UI", 10))
        entry.grid(row=row, column=1, sticky="ew", pady=1, ipady=5)

        if row == 0:
            entry.focus_set()

        parent.columnconfigure(1, weight=1)

    def _add_combo(self, parent, label, variable, values, row):
        tk.Label(
            parent, text=label, font=("Segoe UI", 10, "bold"),
            fg="#25344D", bg="white"
        ).grid(row=row, column=0, sticky="w", pady=1)

        combo = ttk.Combobox(
            parent, textvariable=variable, values=values,
            state="readonly", font=("Segoe UI", 9)
        )
        combo.grid(row=row, column=1, sticky="ew", pady=1, ipady=4)

    def calculate(self):
        try:
            age = int(self.age_var.get().strip())
            height = float(self.height_var.get().strip())
            weight = float(self.weight_var.get().strip())

            if not 18 <= age <= 100:
                raise ValueError("Age must be between 18 and 100.")
            if not 100 <= height <= 250:
                raise ValueError("Height must be between 100 and 250 cm.")
            if not 30 <= weight <= 300:
                raise ValueError("Weight must be between 30 and 300 kg.")

            factor = ACTIVITY_LEVELS[self.activity_var.get()]
            bmr, tdee = calculate_calories(
                age, self.sex_var.get(), height, weight, factor
            )

            self.bmr_label.config(text=f"BMR: {bmr:,} kcal/day")
            self.tdee_label.config(
                text=f"Maintenance: {tdee:,} kcal/day"
            )
            self.loss_label.config(
                text=f"Weight-loss estimate: {max(0, tdee - 500):,} kcal/day"
            )
            self.gain_label.config(
                text=f"Weight-gain estimate: {tdee + 300:,} kcal/day"
            )

        except ValueError as error:
            messagebox.showerror(
                "Check your input",
                str(error) if str(error).startswith(
                    ("Age", "Height", "Weight")
                ) else "Please enter valid numeric values for age, height and weight."
            )

    def reset(self):
        self.age_var.set("")
        self.sex_var.set("Male")
        self.height_var.set("")
        self.weight_var.set("")
        self.activity_var.set("Moderate (3-5 days/week)")
        self.bmr_label.config(text="BMR: — kcal/day")
        self.tdee_label.config(text="Maintenance: — kcal/day")
        self.loss_label.config(text="Weight-loss estimate: — kcal/day")
        self.gain_label.config(text="Weight-gain estimate: — kcal/day")


if __name__ == "__main__":
    app = CalorieCalculator()
    app.mainloop()
