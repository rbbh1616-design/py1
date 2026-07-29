import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import csv
import os

SAVE_FILE = "grade7_averages.csv"

# 13 درس پایه هفتم + واحد پیشنهادی
DEFAULT_SUBJECTS = [
    ("ریاضی", 4),
    ("علوم", 4),
    ("فارسی", 3),
    ("انگلیسی", 2),
    ("عربی", 2),
    ("مطالعات اجتماعی", 2),
    ("قرآن", 1),
    ("پیام‌های آسمان", 1),
    ("فرهنگ و هنر", 1),
    ("کار و فناوری", 1),
    ("تربیت بدنی", 1),
    ("تفکر و سبک زندگی", 1),
    ("انشا", 1),
]

class AverageApp:
    def __init__(self, root):
        self.root = root
        self.root.title("محاسبه‌گر معدل پایه هفتم")
        self.root.geometry("900x700")
        self.root.configure(bg="#eef4fb")

        self.rows = []
        self.last_result = None

        self.style = ttk.Style()
        self.style.theme_use("clam")
        self.style.configure("TButton", font=("Arial", 10))
        self.style.configure("TLabel", font=("Arial", 10), background="#eef4fb")
        self.style.configure("Title.TLabel", font=("Arial", 18, "bold"), foreground="#134e6f", background="#eef4fb")
        self.style.configure("Result.TLabel", font=("Arial", 14, "bold"), foreground="#0b6e4f", background="#eef4fb")

        self.build_ui()
        self.load_history()

    def build_ui(self):
        title = ttk.Label(self.root, text="محاسبه‌گر معدل پایه هفتم", style="Title.TLabel")
        title.pack(pady=12)

        top = ttk.Frame(self.root)
        top.pack(fill="x", padx=15, pady=5)

        self.count_label = ttk.Label(top, text="تعداد دروس: 0")
        self.count_label.pack(side="left")

        ttk.Button(top, text="افزودن درس", command=self.add_row).pack(side="right", padx=5)
        ttk.Button(top, text="حذف درس آخر", command=self.remove_last_row).pack(side="right", padx=5)

        self.canvas = tk.Canvas(self.root, bg="#eef4fb", highlightthickness=0)
        self.canvas.pack(side="left", fill="both", expand=True, padx=(15, 0), pady=10)

        scrollbar = ttk.Scrollbar(self.root, orient="vertical", command=self.canvas.yview)
        scrollbar.pack(side="right", fill="y", pady=10)

        self.canvas.configure(yscrollcommand=scrollbar.set)

        self.scroll_frame = ttk.Frame(self.canvas)
        self.window_id = self.canvas.create_window((0, 0), window=self.scroll_frame, anchor="nw")

        self.scroll_frame.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        self.canvas.bind("<Configure>", self.resize_canvas)

        self.make_header()

        for name, unit in DEFAULT_SUBJECTS:
            self.add_row(name, unit)

        bottom = ttk.Frame(self.root)
        bottom.pack(fill="x", padx=15, pady=10)

        ttk.Button(bottom, text="محاسبه معدل", command=self.calculate).pack(side="left", padx=5)
        ttk.Button(bottom, text="ذخیره نتیجه", command=self.save_result).pack(side="left", padx=5)
        ttk.Button(bottom, text="پاک کردن همه", command=self.clear_all).pack(side="left", padx=5)

        self.result_label = ttk.Label(self.root, text="", style="Result.TLabel")
        self.result_label.pack(pady=8)

        ttk.Label(self.root, text="تاریخچه نتایج ذخیره‌شده:", font=("Arial", 11, "bold")).pack(anchor="w", padx=15)

        self.history_text = tk.Text(self.root, height=8, font=("Arial", 10), wrap="word")
        self.history_text.pack(fill="x", padx=15, pady=(0, 15))

    def resize_canvas(self, event):
        self.canvas.itemconfig(self.window_id, width=event.width)

    def make_header(self):
        header = ttk.Frame(self.scroll_frame)
        header.pack(fill="x", pady=5)

        for i, text in enumerate(["نام درس", "نمره", "واحد", ""]):
            ttk.Label(header, text=text, font=("Arial", 11, "bold")).grid(row=0, column=i, padx=10, sticky="w")

    def add_row(self, subject_name="", unit_value=""):
        frame = ttk.Frame(self.scroll_frame)
        frame.pack(fill="x", pady=3)

        name = ttk.Entry(frame, width=30)
        name.grid(row=0, column=0, padx=10)
        name.insert(0, subject_name)

        score = ttk.Entry(frame, width=15)
        score.grid(row=0, column=1, padx=10)

        unit = ttk.Entry(frame, width=10)
        unit.grid(row=0, column=2, padx=10)
        unit.insert(0, unit_value)

        delete_btn = ttk.Button(frame, text="حذف", command=lambda: self.delete_row(frame))
        delete_btn.grid(row=0, column=3, padx=10)

        self.rows.append({"frame": frame, "name": name, "score": score, "unit": unit})
        self.update_count()

    def delete_row(self, frame):
        for row in self.rows:
            if row["frame"] == frame:
                row["frame"].destroy()
                self.rows.remove(row)
                break
        self.update_count()

    def remove_last_row(self):
        if self.rows:
            row = self.rows.pop()
            row["frame"].destroy()
            self.update_count()

    def update_count(self):
        self.count_label.config(text=f"تعداد دروس: {len(self.rows)}")

    def validate_row(self, name, score, unit):
        name = name.strip()
        if not name:
            raise ValueError("نام درس نباید خالی باشد.")

        try:
            score = float(score)
        except:
            raise ValueError(f"نمره درس «{name}» باید عدد باشد.")

        if not (0 <= score <= 20):
            raise ValueError(f"نمره درس «{name}» باید بین ۰ تا ۲۰ باشد.")

        try:
            unit = float(unit)
        except:
            raise ValueError(f"واحد درس «{name}» باید عدد باشد.")

        if unit <= 0:
            raise ValueError(f"واحد درس «{name}» باید بزرگ‌تر از صفر باشد.")

        return name, score, unit

    def calculate(self):
        try:
            total_weighted = 0
            total_units = 0
            details = []

            for row in self.rows:
                name, score, unit = self.validate_row(
                    row["name"].get(),
                    row["score"].get(),
                    row["unit"].get()
                )
                total_weighted += score * unit
                total_units += unit
                details.append(f"{name}: نمره {score} | واحد {unit}")

            if total_units == 0:
                raise ValueError("مجموع واحدها نمی‌تواند صفر باشد.")

            avg = total_weighted / total_units
            self.last_result = {
                "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "average": round(avg, 2),
                "details": details
            }
            self.result_label.config(text=f"معدل وزنی شما: {avg:.2f}")

        except ValueError as e:
            messagebox.showerror("خطا", str(e))

    def save_result(self):
        if not self.last_result:
            messagebox.showwarning("هشدار", "اول معدل را محاسبه کن.")
            return

        file_exists = os.path.isfile(SAVE_FILE)
        with open(SAVE_FILE, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            if not file_exists:
                writer.writerow(["date", "average", "details"])
            writer.writerow([
                self.last_result["date"],
                self.last_result["average"],
                " | ".join(self.last_result["details"])
            ])

        self.history_text.insert("end", f'{self.last_result["date"]}  ->  معدل: {self.last_result["average"]}\n')
        self.history_text.see("end")
        messagebox.showinfo("ذخیره شد", "نتیجه ذخیره شد.")

    def load_history(self):
        if not os.path.isfile(SAVE_FILE):
            self.history_text.insert("end", "هنوز نتیجه‌ای ذخیره نشده است.\n")
            return

        try:
            with open(SAVE_FILE, "r", encoding="utf-8") as f:
                reader = csv.reader(f)
                rows = list(reader)
                for row in rows[1:]:
                    if len(row) >= 2:
                        self.history_text.insert("end", f"{row[0]}  ->  معدل: {row[1]}\n")
        except:
            self.history_text.insert("end", "خواندن تاریخچه با خطا مواجه شد.\n")

    def clear_all(self):
        for row in self.rows:
            row["frame"].destroy()
        self.rows.clear()
        self.result_label.config(text="")
        self.update_count()

        self.history_text.delete("1.0", "end")
        self.history_text.insert("end", "تاریخچه پاک شد.\n")

if __name__ == "__main__":
    root = tk.Tk()
    app = AverageApp(root)
    root.mainloop()


