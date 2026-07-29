import tkinter as tk
import math

# تابع محاسبه
def click(event):
    text = event.widget.cget("text")
    if text == "=":
        try:
            # جایگزینی توابع ریاضی با math.<func>
            expression = entry.get()
            expression = expression.replace("^", "**")
            for func in ["sin", "cos", "tan", "sqrt", "log", "pi", "e"]:
                expression = expression.replace(func, f"math.{func}")
            result = eval(expression)
            entry.delete(0, tk.END)
            entry.insert(tk.END, str(result))
        except Exception:
            entry.delete(0, tk.END)
            entry.insert(tk.END, "خطا")
    elif text == "C":
        entry.delete(0, tk.END)
    else:
        entry.insert(tk.END, text)

# پنجره اصلی
root = tk.Tk()
root.title("bh حساب")
root.geometry("400x550")
root.resizable(False, False)
root.configure(bg="#222")

# بخش نمایشگر
entry = tk.Entry(root, font=("Consolas", 20), justify="right", bg="#eee", fg="#000", bd=10)
entry.pack(fill=tk.BOTH, ipadx=8, pady=10)

# دکمه‌ها
button_texts = [
    ["7", "8", "9", "/", "sin"],
    ["4", "5", "6", "*", "cos"],
    ["1", "2", "3", "-", "tan"],
    ["0", ".", "(", ")", "sqrt"],
    ["log", "pi", "e", "^", "+"],
    ["C", "="]
]

for row in button_texts:
    frame = tk.Frame(root, bg="#222")
    frame.pack(expand=True, fill="both")
    for char in row:
        button = tk.Button(frame, text=char, font=("Consolas", 18), relief="ridge",
                           border=2, bg="#444", fg="white", padx=10, pady=10)
        button.pack(side="left", expand=True, fill="both")
        button.bind("<Button-1>", click)

root.mainloop()



