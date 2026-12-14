import os
import tkinter as tk
from tkinter import messagebox

IN_DISTRICT_RATE = 250.00
OUT_DISTRICT_RATE = 500.00
RESULTS_FILE = "results.txt"


def calc_tuition(credits, district_code):
    if district_code == "I":
        return credits * IN_DISTRICT_RATE
    return credits * OUT_DISTRICT_RATE


def format_result(last_name, credits, district_code, tuition):
    header = f"{'Last name':<14}{'Credits':>8}{'District':>10}{'Tuition':>14}"
    line = f"{last_name:<14}{credits:>8}{district_code:>10}{'$' + format(tuition, ',.2f'):>14}"
    return header + "\n" + "-" * 46 + "\n" + line


def save_results(text):
    is_new_file = not os.path.exists(RESULTS_FILE)
    file = open(RESULTS_FILE, "a")
    if is_new_file:
        file.write("Tuition results\n")
        file.write("=" * 46 + "\n")
    file.write(text + "\n\n")
    file.close()


class TuitionApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Tuition Calculator")

        tk.Label(root, text="Student last name:").grid(row=0, column=0, sticky="e", padx=5, pady=5)
        self.name_entry = tk.Entry(root)
        self.name_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(root, text="Credit hours:").grid(row=1, column=0, sticky="e", padx=5, pady=5)
        self.credits_entry = tk.Entry(root)
        self.credits_entry.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(root, text="District code (I or O):").grid(row=2, column=0, sticky="e", padx=5, pady=5)
        self.district_entry = tk.Entry(root)
        self.district_entry.grid(row=2, column=1, padx=5, pady=5)

        tk.Button(root, text="Calculate", command=self.calculate).grid(row=3, column=0, columnspan=2, pady=5)

        self.result_label = tk.Label(root, text="", font=("Courier", 11), justify="left")
        self.result_label.grid(row=4, column=0, columnspan=2, padx=10, pady=10)

    def calculate(self):
        last_name = self.name_entry.get().strip()
        district_code = self.district_entry.get().strip().upper()

        try:
            credits = int(self.credits_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Credit hours must be a whole number.")
            return

        if last_name == "" or district_code not in ("I", "O"):
            messagebox.showerror("Error", "Enter a last name and a district code of I or O.")
            return

        tuition = calc_tuition(credits, district_code)
        text = format_result(last_name, credits, district_code, tuition)

        self.result_label.config(text=text)
        print(text)
        save_results(text)


if __name__ == "__main__":
    window = tk.Tk()
    app = TuitionApp(window)
    window.mainloop()
