import tkinter as tk
import random

# Création de la fenêtre principale
root = tk.Tk()
root.title("Pierre Papier Ciseaux - Phase 3")
root.geometry("400x350")
root.config(bg="lightblue")

# Variables
Result = tk.StringVar()  # Variable pour afficher le résultat

# Fonctions
def play():
    user_choice = user_entry.get().capitalize()
    choices = ["Pierre", "Papier", "Ciseaux"]
    
    if user_choice not in choices:
        Result.set("❌ Choix invalide !")
        return
    
    comp_choice = random.choice(choices)
    
    if user_choice == comp_choice:
        result_text = f"Toi : {user_choice} | Ordi : {comp_choice}\n⚖️ Égalité"
    elif (user_choice == "Pierre" and comp_choice == "Ciseaux") or \
         (user_choice == "Ciseaux" and comp_choice == "Papier") or \
         (user_choice == "Papier" and comp_choice == "Pierre"):
        result_text = f"Toi : {user_choice} | Ordi : {comp_choice}\n🎉 Tu gagnes !"
    else:
        result_text = f"Toi : {user_choice} | Ordi : {comp_choice}\n💻 L'ordinateur gagne !"
    
    Result.set(result_text)

def Reset():
    user_entry.delete(0, tk.END)
    Result.set("")

def Exit():
    root.destroy()

# Widgets
title_label = tk.Label(root, text="Pierre Papier Ciseaux", font=("Arial", 16), bg="lightblue")
title_label.pack(pady=10)

instruction_label = tk.Label(root, text="Choisis : Pierre, Papier ou Ciseaux", bg="lightblue")
instruction_label.pack(pady=5)

user_entry = tk.Entry(root)
user_entry.pack(pady=5)

# Champ pour afficher le résultat
result_entry = tk.Entry(root, textvariable=Result, width=50, justify="center", state="readonly")
result_entry.pack(pady=10)

# Boutons
play_button = tk.Button(root, text="PLAY", width=10, command=play)
play_button.pack(pady=5)

reset_button = tk.Button(root, text="RESET", width=10, command=Reset)
reset_button.pack(pady=5)

exit_button = tk.Button(root, text="EXIT", width=10, command=Exit)
exit_button.pack(pady=5)

# Exécution de l'application
root.mainloop()