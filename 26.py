import customtkinter as ctk
    
class Calculator(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title('Simple Calculator')
        self.geometry('300x400')
        
        # Display
        self.display = ctk.CTkEntry(self, width=250, height=40, font=('', 16))
        self.display.pack(pady=20)
        
        # Buttons frame
        button_frame = ctk.CTkFrame(self)
        button_frame.pack(pady=10)
        
        # Button layout
        buttons = [
            ['7', '8', '9', '/'],
            ['4', '5', '6', '*'],
            ['1', '2', '3', '-'],
            ['0', '.', '=', '+']
        ]
        
        for i, row in enumerate(buttons):
            for j, text in enumerate(row):
                btn = ctk.CTkButton(button_frame, text=text, width=50, height=50)
                btn.grid(row=i, column=j, padx=2, pady=2)
                btn.configure(command=lambda t=text: self.button_click(t))
        
        self.result = ''
    
    def button_click(self, value):
        if value == '=':
            try:
                result = eval(self.result)
                self.display.delete(0, ctk.END)
                self.display.insert(0, str(result))
                self.result = str(result)
            except:
                self.display.delete(0, ctk.END)
                self.display.insert(0, 'Error')
        else:
            self.result += value
            self.display.delete(0, ctk.END)
            self.display.insert(0, self.result)
    
    
# Run the calculator
app = Calculator()
app.mainloop()