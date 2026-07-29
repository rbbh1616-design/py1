import tkinter as tk
from tkinter import Menu

# تنظیمات اصلی پنجره
root = tk.Tk()
root.title("منوی سفارشی زیبا")
root.geometry("500x350")
root.configure(bg="#ecf0f1") # پس‌زمینه روشن و ملایم

# ساخت منوبار اصلی با استایل
menubar = Menu(root, bg="#34495e", fg="white", font=("Arial", 11, "bold")) # رنگ تیره و متن سفید برای منوبار

# ساخت منوی "پرونده" (File)
file_menu = Menu(menubar, tearoff=0, bg="#ffffff", fg="#2c3e50", font=("Arial", 10)) # پس‌زمینه سفید، متن تیره
file_menu.add_command(label="ایجاد فایل جدید", command=lambda: print("ایجاد فایل جدید"))
file_menu.add_command(label="باز کردن فایل", command=lambda: print("باز کردن فایل"))
file_menu.add_separator() # جداکننده
file_menu.add_command(label="ذخیره", command=lambda: print("ذخیره فایل"))
file_menu.add_command(label="خروج", command=root.quit) # بستن برنامه

# ساخت منوی "ویرایش" (Edit)
edit_menu = Menu(menubar, tearoff=0, bg="#ffffff", fg="#2c3e50", font=("Arial", 10))
edit_menu.add_command(label="کپی", command=lambda: print("کپی"))
edit_menu.add_command(label="چسباندن", command=lambda: print("چسباندن"))

# ساخت منوی "راهنما" (Help)
help_menu = Menu(menubar, tearoff=0, bg="#ffffff", fg="#2c3e50", font=("Arial", 10))
help_menu.add_command(label="درباره ما", command=lambda: print("نمایش اطلاعات درباره ما"))

# اضافه کردن منوها به نوار منو
menubar.add_cascade(label="پرونده", menu=file_menu)
menubar.add_cascade(label="ویرایش", menu=edit_menu)
menubar.add_cascade(label="راهنما", menu=help_menu)

# *** اتصال منوبار به پنجره ***
root.configure(menu=menubar)

# اضافه کردن یک لیبل به پنجره
label = tk.Label(root, text="به برنامه خوش آمدید!", bg="#ecf0f1", font=("Helvetica", 16, "bold"))
label.pack(pady=100) # اضافه کردن کمی فاصله عمودی

# اجرای حلقه اصلی برنامه
root.mainloop()


