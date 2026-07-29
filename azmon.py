import tkinter as tk
from tkinter import ttk, messagebox
import random
import time

# -----------------------------
# منطق سوال‌ها (فعلاً بر اساس مباحث رایج)
# -----------------------------

TOPICS = {
    "کسرها و اعشار": ["fractions"],
    "نسبت و درصد": ["percent"],
    "توان و ریشه (ساده)": ["powers"],
    "عبارت‌های عددی": ["expressions"],
    "معادله پایه": ["linear"],
    # اگر خواستی فصل‌های واقعی کتابت را جایگزین می‌کنیم
}

DIFFICULTY_WEIGHTS = {
    "آسان": {"fractions": 1, "percent": 1, "powers": 1, "expressions": 1, "linear": 1},
    "متوسط": {"fractions": 1.2, "percent": 1.2, "powers": 1.2, "expressions": 1.2, "linear": 1.2},
    "سخت": {"fractions": 1.5, "percent": 1.5, "powers": 1.5, "expressions": 1.5, "linear": 1.5},
}

def pick_topic(selected_topic_keys, difficulty):
    # selected_topic_keys: لیست کلیدهای مثل "fractions" ...
    weights = DIFFICULTY_WEIGHTS[difficulty]
    keys = selected_topic_keys
    # وزن‌ها را از difficulty می‌گیریم
    w = [weights.get(k, 1) for k in keys]
    return random.choices(keys, weights=w, k=1)[0]

def make_distractors(correct, difficulty, kind="int"):
    """
    ساخت 3 گزینه‌ی غلط نزدیک به پاسخ درست.
    تلاش می‌کند گزینه‌ها تکراری نشوند.
    """
    distractors = set()
    tries = 0
    # پارامتر خطا با سطح
    if difficulty == "آسان":
        delta_options = [1, 2, 3, 4, 5]
    elif difficulty == "متوسط":
        delta_options = [2, 3, 5, 7, 9]
    else:
        delta_options = [3, 5, 7, 9, 12]

    while len(distractors) < 3 and tries < 500:
        tries += 1
        d = random.choice(delta_options)
        if random.random() < 0.5:
            cand = correct + d
        else:
            cand = correct - d

        # برای اطمینان: جواب باید عدد معنادار باشد
        if kind == "int":
            if cand == correct:
                continue
            # اجازه بده مقادیر منفی هم ایجاد نشه مگر لازم
            if abs(cand) > 10_000:
                continue
            distractors.add(int(cand))
        else:
            # برای اعشار
            if abs(cand - correct) < 1e-6:
                continue
            if cand < -1e6 or cand > 1e6:
                continue
            distractors.add(float(cand))

    return list(distractors)[:3]

def generate_question(difficulty, enabled_topics):
    """
    enabled_topics: لیست کلیدهای m مثل ["fractions","percent",...]
    خروجی:
      question_text, options(list of 4), correct_index(0..3)
    """
    kind = None
    topic = pick_topic(enabled_topics, difficulty)

    # درصد
    if topic == "percent":
        # سخت‌تر => اعداد بزرگ‌تر و درصدهای متنوع‌تر
        if difficulty == "آسان":
            base = random.randint(20, 120)
            p = random.choice([10, 20, 25, 30, 40, 50])
        elif difficulty == "متوسط":
            base = random.randint(30, 250)
            p = random.choice([10, 12, 15, 20, 25, 30, 33, 40, 50])
        else:
            base = random.randint(50, 400)
            p = random.choice([12, 15, 18, 20, 25, 30, 33, 40, 50, 60])

        correct = (p * base) / 100
        # برای مقیاس مناسب (اگر صحیح بود integer)
        if abs(correct - round(correct)) < 1e-9:
            kind = "int"
            correct_int = int(round(correct))
            correct_value = correct_int
            distractors = make_distractors(correct_value, difficulty, kind="int")
        else:
            # اعشار: گرد کردن به یک یا دو رقم اعشار
            if difficulty == "آسان":
                correct_value = round(correct, 2)
            else:
                correct_value = round(correct, 2)
            kind = "float"
            distractors = make_distractors(correct_value, difficulty, kind="float")

        question_text = f"مقدار {p}% از {base} را حساب کنید."
        options = [correct_value] + distractors

    # توان
    elif topic == "powers":
        if difficulty == "آسان":
            a = random.randint(2, 6)
            b = random.randint(2, 3)
        elif difficulty == "متوسط":
            a = random.randint(2, 8)
            b = random.randint(2, 4)
        else:
            a = random.randint(2, 9)
            b = random.randint(2, 5)

        correct_value = a ** b
        kind = "int"
        distractors = make_distractors(correct_value, difficulty, kind="int")
        question_text = f"{a}^{b} را حساب کنید."
        options = [correct_value] + distractors

    # عبارت‌های عددی
    elif topic == "expressions":
        if difficulty == "آسان":
            a = random.randint(5, 25)
            b = random.randint(5, 25)
            c = random.randint(1, 10)
            question_text = f"مقدار {a} + {b} - {c} را حساب کنید."
            correct_value = a + b - c
        elif difficulty == "متوسط":
            a = random.randint(8, 40)
            b = random.randint(8, 40)
            c = random.randint(5, 20)
            d = random.randint(1, 10)
            # دو مرحله‌ای
            question_text = f"مقدار {a} + {b} - {c} + {d} را حساب کنید."
            correct_value = a + b - c + d
        else:
            a = random.randint(10, 60)
            b = random.randint(10, 60)
            c = random.randint(5, 30)
            d = random.randint(1, 20)
            question_text = f"مقدار {a} + {b} - {c} + {d} را حساب کنید."
            correct_value = a + b - c + d

        kind = "int"
        distractors = make_distractors(correct_value, difficulty, kind="int")
        options = [correct_value] + distractors

    # معادله پایه: x + k = n
    elif topic == "linear":
        if difficulty == "آسان":
            k = random.randint(5, 20)
            x = random.randint(1, 15)
        elif difficulty == "متوسط":
            k = random.randint(10, 30)
            x = random.randint(5, 25)
        else:
            k = random.randint(15, 45)
            x = random.randint(1, 35)

        n = x + k
        correct_value = x
        kind = "int"
        distractors = make_distractors(correct_value, difficulty, kind="int")
        question_text = f"اگر x + {k} = {n} باشد، x را پیدا کنید."
        options = [correct_value] + distractors

    # کسر
    elif topic == "fractions":
        # با سخت‌تر شدن، مخرج/صورت‌ها بزرگ‌تر
        if difficulty == "آسان":
            pairs = [(1,2),(1,4),(3,4),(2,3),(1,5),(4,5),(3,5)]
        elif difficulty == "متوسط":
            pairs = [(1,2),(1,3),(2,5),(3,5),(4,7),(5,8),(3,8),(7,10),(2,7)]
        else:
            pairs = [(3,7),(5,8),(7,12),(4,9),(6,11),(8,15),(9,16),(5,12),(11,18)]

        num, den = random.choice(pairs)
        correct_value = num / den
        kind = "float"
        # اعشار را دو رقم نمایش می‌دهیم
        correct_value = round(correct_value, 2)

        distractors = make_distractors(correct_value, difficulty, kind="float")
        question_text = f"{num}/{den} را به صورت اعشاری بنویسید."
        options = [correct_value] + distractors

    else:
        raise ValueError("topic unknown")

    # شات‌گلاس: گزینه‌ها 4تایی و غیرتکراری
    # بعضی مواقع distractors ممکن است تکرار شوند؛ بنابراین نهایی‌سازی می‌کنیم
    unique_opts = []
    for o in options:
        if o not in unique_opts:
            unique_opts.append(o)
    while len(unique_opts) < 4:
        # اگر کمتر شد، یک distractor اضافه کن
        # برای سادگی: چند عدد نزدیک‌تر
        extra = unique_opts[0] + random.choice([-3,-2,-1,1,2,3]) * (2 if difficulty=="سخت" else 1)
        if extra not in unique_opts:
            unique_opts.append(extra)
    unique_opts = unique_opts[:4]

    random.shuffle(unique_opts)
    correct_index = unique_opts.index(options[0]) if options[0] in unique_opts else unique_opts.index(correct_value)

    # اگر گزینه‌ها float هستند، بهتر است متن‌شان یکسان‌سازی شود
    def fmt(o):
        if isinstance(o, float):
            return f"{o:.2f}".replace(".", "٫")
        return str(o)

    options_str = [fmt(o) for o in unique_opts]

    return question_text, options_str, unique_opts.index(correct_value)

# -----------------------------
# GUI
# -----------------------------

class ExamGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("آزمون ریاضی هفتم دبیرستان شهید عبدالعلی مرادی")
        self.root.geometry("900x600")

        self.history = []  # چندین آزمون مختلف

        self.difficulty = tk.StringVar(value="آسان")
        self.mode = tk.StringVar(value="all")  # all or per
        self.num_questions = tk.IntVar(value=10)

        self.selected_topic_vars = {}
        topics_list = list(TOPICS.keys())

        # --- بالای صفحه: تنظیمات
        top = ttk.Frame(root, padding=10)
        top.pack(fill="x")

        ttk.Label(top, text="سطح:").grid(row=0, column=0, sticky="w")
        combo = ttk.Combobox(top, textvariable=self.difficulty, values=["آسان","متوسط","سخت"], width=10, state="readonly")
        combo.grid(row=0, column=1, sticky="w", padx=5)

        ttk.Label(top, text="تعداد سوال:").grid(row=0, column=2, sticky="w", padx=(20,0))
        ttk.Spinbox(top, from_=5, to=30, textvariable=self.num_questions, width=7).grid(row=0, column=3, sticky="w", padx=5)

        ttk.Label(top, text="انتخاب فصل‌ها:").grid(row=1, column=0, sticky="w", pady=(10,0))

        rb_all = ttk.Radiobutton(top, text="همه فصل‌ها", variable=self.mode, value="all")
        rb_per = ttk.Radiobutton(top, text="تک‌تک فصل‌ها", variable=self.mode, value="per")
        rb_all.grid(row=1, column=1, sticky="w", padx=5, pady=(10,0))
        rb_per.grid(row=1, column=2, sticky="w", padx=5, pady=(10,0))

        self.topics_frame = ttk.LabelFrame(top, text="فصل‌ها", padding=10)
        self.topics_frame.grid(row=2, column=0, columnspan=4, sticky="ew", pady=(10,0))
        self.topics_frame.columnconfigure(0, weight=1)

        for i, t in enumerate(topics_list):
            v = tk.BooleanVar(value=True)
            self.selected_topic_vars[t] = v
            chk = ttk.Checkbutton(self.topics_frame, text=t, variable=v)
            chk.grid(row=i//2, column=i%2, sticky="w", padx=5, pady=3)

        # --- وسط: سوال و گزینه‌ها
        mid = ttk.Frame(root, padding=10)
        mid.pack(fill="both", expand=True)

        self.question_label = ttk.Label(mid, text=" آماده‌اید؟ روی «شروع آزمون» بزنید. و خود را امتحان کنید", font=("Tahoma", 14))
        self.question_label.pack(anchor="w", pady=(0,10))

        self.progress_label = ttk.Label(mid, text="سوال 0 از 0")
        self.progress_label.pack(anchor="w", pady=(0,10))

        self.options_frame = ttk.LabelFrame(mid, text="گزینه‌ها", padding=10)
        self.options_frame.pack(fill="x")

        self.option_buttons = []
        for i in range(4):
            b = ttk.Button(self.options_frame, text=f"گزینه {i+1}", width=60)
            b.pack(anchor="w", pady=6)
            b.configure(command=lambda idx=i: self.select_option(idx))
            self.option_buttons.append(b)

        # --- پایین: کنترل‌ها و نتیجه
        bottom = ttk.Frame(root, padding=10)
        bottom.pack(fill="x")

        self.current_choice = tk.IntVar(value=-1)

        self.start_btn = ttk.Button(bottom, text="شروع آزمون", command=self.start_exam)
        self.start_btn.pack(side="left")

        self.next_btn = ttk.Button(bottom, text="بعدی", command=self.next_question, state="disabled")
        self.next_btn.pack(side="left", padx=10)

        self.skip_btn = ttk.Button(bottom, text="رد کردن", command=self.skip_question, state="disabled")
        self.skip_btn.pack(side="left")

        self.new_btn = ttk.Button(bottom, text="آزمون جدید", command=self.start_exam)
        self.new_btn.pack(side="right")

        # تاریخچه آزمون‌ها
        self.history_box = ttk.LabelFrame(bottom, text="تاریخچه آزمون‌ها", padding=10)
        self.history_box.pack(side="right", padx=(10,0), fill="y")

        self.history_text = tk.Text(self.history_box, width=35, height=8, state="disabled")
        self.history_text.pack()

        self.status_label = ttk.Label(bottom, text="", foreground="blue")
        self.status_label.pack(anchor="w", side="bottom", pady=(10,0))

        self.reset_exam_state()

        # اگر حالت تک‌تک فصل‌ها انتخاب شد، چک‌ها فعال شوند
        self.mode.trace_add("write", lambda *_: self.update_topic_check_state())
        self.update_topic_check_state()

    def update_topic_check_state(self):
        if self.mode.get() == "all":
            # غیرفعال
            for v in self.selected_topic_vars.values():
                v.set(True)
            for child in self.topics_frame.winfo_children():
                child.configure(state="disabled")
        else:
            for child in self.topics_frame.winfo_children():
                child.configure(state="normal")

    def reset_exam_state(self):
        self.exam_questions = []
        self.current_index = 0
        self.user_answers = []
        self.score = 0

        self.selected_correct = False
        self.current_question = None

        self.question_label.config(text="آماده‌اید؟ روی «شروع آزمون» بزنید.")
        self.progress_label.config(text="سوال 0 از 0")
        for b in self.option_buttons:
            b.config(text="...", state="normal")
        self.next_btn.config(state="disabled")
        self.skip_btn.config(state="disabled")
        self.current_choice.set(-1)
        self.status_label.config(text="")

    def get_enabled_topics(self):
        if self.mode.get() == "all":
            # همه کلیدهای TOPICS
            keys = []
            for v in TOPICS.values():
                keys.extend(v)
            return keys
        else:
            enabled = []
            for topic_name, var in self.selected_topic_vars.items():
                if var.get():
                    enabled.extend(TOPICS[topic_name])
            return enabled if enabled else []

    def start_exam(self):
        enabled_topics = self.get_enabled_topics()
        if not enabled_topics:
            messagebox.showwarning("هشدار", "حداقل یک فصل را انتخاب کنید.")
            return

        self.reset_exam_state()

        n = self.num_questions.get()
        difficulty = self.difficulty.get()
        # ساخت سوال‌ها
        for _ in range(n):
            q_text, options, correct_idx = generate_question(difficulty, enabled_topics)
            self.exam_questions.append({
                "q": q_text,
                "options": options,
                "correct_idx": correct_idx
            })

        self.user_answers = [None] * n
        self.current_index = 0
        self.score = 0

        self.status_label.config(text=f"آزمون شروع شد! سطح: {difficulty}")
        self.show_question()

    def show_question(self):
        qobj = self.exam_questions[self.current_index]
        self.current_question = qobj

        self.question_label.config(text=qobj["q"])
        self.progress_label.config(
            text=f"سوال {self.current_index+1} از {len(self.exam_questions)}"
        )

        self.current_choice.set(-1)

        for i, b in enumerate(self.option_buttons):
            b.config(
                text=f"{chr(65+i)}) {qobj['options'][i]}",
                state="normal",
                style="TButton"
            )

        self.next_btn.config(state="disabled")
        self.skip_btn.config(state="normal")

    def select_option(self, idx):
        if self.current_choice.get() != -1:
            return  # اجازه تغییر نداره تا بعدی

        self.current_choice.set(idx)

        # بررسی و قفل کردن گزینه‌ها
        correct_idx = self.current_question["correct_idx"]
        self.user_answers[self.current_index] = idx

        # نمایش رنگ‌ها
        for i, b in enumerate(self.option_buttons):
            b.config(state="disabled")
            if i == correct_idx:
                b.config(style="Correct.TButton")
            elif i == idx:
                b.config(style="Wrong.TButton")

        is_correct = (idx == correct_idx)
        if is_correct:
            self.score += 1
            self.status_label.config(text="✅ درست!")
        else:
            self.status_label.config(text=f"❌ نادرست. جواب صحیح: {self.current_question['options'][correct_idx]}")

        self.next_btn.config(state="normal")

    def skip_question(self):
        if self.user_answers[self.current_index] is not None:
            return
        self.user_answers[self.current_index] = -1  # skipped
        self.status_label.config(text="⏭️ رد شد.")
        # قفل گزینه‌ها و نمایش
        correct_idx = self.current_question["correct_idx"]
        for i, b in enumerate(self.option_buttons):
            b.config(state="disabled")
            if i == correct_idx:
                b.config(style="Correct.TButton")

        self.next_btn.config(state="normal")

    def next_question(self):
        if self.current_index + 1 >= len(self.exam_questions):
            self.finish_exam()
        else:
            self.current_index += 1
            self.show_question()

    def finish_exam(self):
        total = len(self.exam_questions)
        score = self.score
        percent = (score / total) * 100

        timestamp = time.strftime("%Y-%m-%d %H:%M")
        record = {
            "time": timestamp,
            "difficulty": self.difficulty.get(),
            "total": total,
            "score": score,
            "percent": percent
        }
        self.history.append(record)

        # نمایش نتیجه
        msg = f"نتیجه آزمون:\n\n" \
              f"نمره: {score} از {total}\n" \
              f"درصد: {percent:.0f}%\n\n" \
              f"ممنون! آزمون جدید می‌تونی بزنی."
        messagebox.showinfo("پایان آزمون", msg)

        self.status_label.config(text=f"پایان آزمون ✅ نمره {score}/{total} ({percent:.0f}%)")

        self.update_history_box()

        # نمایش سوال‌ها غیرفعال
        for b in self.option_buttons:
            b.config(state="disabled")

        self.next_btn.config(state="disabled")
        self.skip_btn.config(state="disabled")

    def update_history_box(self):
        self.history_text.config(state="normal")
        self.history_text.delete("1.0", tk.END)

        # آخرین 5 آزمون
        for rec in self.history[-5:]:
            line = f"{rec['time']} | {rec['difficulty']} | {rec['score']}/{rec['total']} ({rec['percent']:.0f}%)\n"
            self.history_text.insert(tk.END, line)

        self.history_text.config(state="disabled")


def main():
    root = tk.Tk()

    # استایل‌ها
    style = ttk.Style(root)
    # بعضی سیستم‌ها theme default دارن؛ این‌ها به شکل رنگی کمک می‌کنه
    style.configure("Correct.TButton", foreground="green")
    style.configure("Wrong.TButton", foreground="red")

    app = ExamGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()


