import customtkinter as ctk
import math
import screeninfo

ctk.set_appearance_mode("system")
ctk.set_default_color_theme("styles.json") #CyberBug2077

app = ctk.CTk()
app.title("Калькулятор")
screens = screeninfo.get_monitors()
width = screens[0].width
height = screens[0].height
app.geometry(f"{width/4.13}x{height/2.32}")

entry = ctk.CTkEntry(app, width=380, height=50, font=("Times New Roman", 20))
entry.pack(pady=10)

def n_sqrt(x, n):
    return math.pow(x, 1/n)

def calculating():
    try:
        expr = entry.get()
        result = eval(expr, {**math.__dict__, "n_sqrt": n_sqrt})
        entry.delete(0, "end")
        entry.insert(0, str(result))
    except:
        entry.delete(0, "end")
        entry.insert(0, "Не надо так делать")

def press(key):
    if key == "=":
        calculating()
    elif key == "C":
        entry.delete(0, "end")
    elif key == "^":
        entry.insert("end", "**")
    elif key == "√":
        entry.insert("end", "sqrt(")
    elif key == "ⁿ√":
        entry.insert("end", "n_sqrt(")
    else:
        entry.insert("end", key)

frame = ctk.CTkFrame(app)
frame.pack(pady=20)

buttons = [
    "sin","cos","tan","log","√","ⁿ√",
    "(",")","^","pi","e",
    "7","8","9","/","C",
    "4","5","6","*","-",
    "1","2","3","+","%",
    "0",".",",","="
]

row, col = 0, 0
for b in buttons:
    btn = ctk.CTkButton(frame, text=b, width=70, height=50,
                        command=lambda x=b: press(x))
    btn.grid(row=row, column=col, padx=5, pady=5)
    col += 1
    if col > 4:
        col = 0
        row += 1

app.mainloop()