import json
import tkinter as tk
from tkinter import ttk
import calendar
from datetime import datetime

FILE = "events.json"
selected_day = None

# ----------------------------
# Mois en version courte
# ----------------------------
months = {
    "jan.": 1,
    "fév.": 2,
    "mar.": 3,
    "avr.": 4,
    "mai": 5,
    "juin": 6,
    "juil.": 7,
    "août": 8,
    "sep.": 9,
    "oct.": 10,
    "nov.": 11,
    "déc.": 12
}

# ----------------------------
# Charger les événements
# ----------------------------
def load_events():
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except:
        return {}

# ----------------------------
# Sauvegarder un événement
# ----------------------------
def save_event():
    global selected_day

    if selected_day is None:
        status.config(text="Choisis un jour")
        return

    title = entry_title.get()
    desc = entry_desc.get()
    img = entry_img.get()

    month = months[month_var.get()]
    year = year_var.get()

    key = f"{year}-{month}-{selected_day}"

    data = load_events()

    if key not in data:
        data[key] = []

    data[key].append({
        "title": title,
        "description": desc,
        "image": img
    })

    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

    status.config(text="Evénement ajouté !")

# ----------------------------
# Quand on clique sur un jour
# ----------------------------
def select_day(day):
    global selected_day
    selected_day = day
    label_selected.config(text=f"Jour sélectionné : {day}")

# ----------------------------
# Générer le calendrier
# ----------------------------
def generate_calendar():

    for widget in frame_calendar.winfo_children():
        widget.destroy()

    month_text = month_var.get()
    month = months[month_text]
    year = year_var.get()

    cal = calendar.monthcalendar(year, month)

    # jours semaine
    days = ["Lun", "Mar", "Mer", "Jeu", "Ven", "Sam", "Dim"]
    for i, d in enumerate(days):
        tk.Label(frame_calendar, text=d, font=("Arial", 10, "bold")).grid(row=0, column=i)

    # jours du mois
    row = 1
    for week in cal:
        col = 0
        for day in week:
            if day != 0:
                btn = tk.Button(frame_calendar, text=day, width=4,
                                command=lambda d=day: select_day(d))
                btn.grid(row=row, column=col, padx=3, pady=3)
            col += 1
        row += 1

# ----------------------------
# Fenêtre principale
# ----------------------------
root = tk.Tk()
root.title("Niwa Team Agenda Editor")
root.geometry("500x600")

# ----------------------------
# Sélection mois / année
# ----------------------------
frame_top = tk.Frame(root)
frame_top.pack(pady=10)

month_var = tk.StringVar(value="mar.")   # mois actuel au démarrage

tk.Label(frame_top, text="Mois :").grid(row=0, column=0)

month_menu = ttk.Combobox(
    frame_top,
    textvariable=month_var,
    values=list(months.keys()),
    width=6
)
month_menu.grid(row=0, column=1, padx=5)

year_var = tk.IntVar(value=datetime.now().year)

tk.Label(frame_top, text="Année :").grid(row=0, column=2)

year_menu = ttk.Combobox(
    frame_top,
    textvariable=year_var,
    values=list(range(2024, 2035)),
    width=7
)
year_menu.grid(row=0, column=3, padx=5)

tk.Button(frame_top, text="Afficher", command=generate_calendar).grid(row=0, column=4, padx=5)

# ----------------------------
# Calendrier
# ----------------------------
frame_calendar = tk.Frame(root)
frame_calendar.pack(pady=10)

generate_calendar()

label_selected = tk.Label(root, text="Jour sélectionné : aucun")
label_selected.pack(pady=5)

# ----------------------------
# Formulaire événement
# ----------------------------
tk.Label(root, text="Titre").pack()
entry_title = tk.Entry(root, width=40)
entry_title.pack()

tk.Label(root, text="Description").pack()
entry_desc = tk.Entry(root, width=40)
entry_desc.pack()

tk.Label(root, text="Image (nom du fichier)").pack()
entry_img = tk.Entry(root, width=40)
entry_img.pack()

tk.Button(root, text="Ajouter événement", command=save_event).pack(pady=10)

status = tk.Label(root, text="")
status.pack()

root.mainloop()