import tkinter as tk   # Tuodaan Tkinter, jolla luodaan ikkuna ja napit

# Tämä funktio lisää numeron tai merkin syötekenttään
def press(key):
    entry.insert(tk.END, key)

# Tämä tyhjentää syötekentän
def clear():
    entry.delete(0, tk.END)

# Tämä laskee tuloksen ja näyttää sen syötekentässä
def calculate():
    try:
        result = eval(entry.get())  # eval suorittaa matemaattisen lausekkeen
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
    except Exception:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

# Luodaan pääikkuna
root = tk.Tk()
root.title("Calculator")

# Luodaan syötekenttä, johon käyttäjä kirjoittaa laskun
entry = tk.Entry(root, width=25, font=("Arial", 14))
entry.grid(row=0, column=0, columnspan=4)

# Määritellään napit: numeroita, operaattoreita ja toimintoja
buttons = [
    ("7",1,0), ("8",1,1), ("9",1,2), ("/",1,3),
    ("4",2,0), ("5",2,1), ("6",2,2), ("*",2,3),
    ("1",3,0), ("2",3,1), ("3",3,2), ("-",3,3),
    ("0",4,0), (".",4,1), ("=",4,2), ("+",4,3),
    ("C",5,0), ("(",5,1), (")",5,2), ("sqrt",5,3)
]

# Luodaan kaikki napit silmukassa
for (text, row, col) in buttons:
    if text == "=":
        action = calculate
    elif text == "C":
        action = clear
    elif text == "sqrt":
        action = lambda: press("math.sqrt(")
    else:
        action = lambda x=text: press(x)
    
    tk.Button(root, text=text, width=6, height=2, command=action)\
        .grid(row=row, column=col, padx=2, pady=2)

# Käynnistetään käyttöliittymä
root.mainloop()
