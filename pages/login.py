from tkinter import *
from tkinter import messagebox
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..')))
from pages.dashbaord import Dashbaord
from tkinter import Tk

class Login:
    def __init__(self, root):
        self.root = root

        largeur_ecran = self.root.winfo_screenwidth()
        hauteur_ecran = self.root.winfo_screenheight()
        largeur = 500
        hauteur = 300
        position_x = (largeur_ecran - largeur) // 2
        position_y = (hauteur_ecran - hauteur) // 2
        self.root.geometry(f"{largeur}x{hauteur}+{position_x}+{position_y}")
        self.root.title("Connexion")
        self.root.config(bg="white")
        self.root.resizable(False, False)

        Label(root, text="Nom d'utilisateur", font=("Arial", 14), bg="white").pack(pady=10)
        self.username_entry = Entry(root, font=("Arial", 14))
        self.username_entry.pack()

        Label(root, text="Mot de passe", font=("Arial", 14), bg="white").pack(pady=10)
        self.password_entry = Entry(root, show="*", font=("Arial", 14))
        self.password_entry.pack()

        Button(root, text="Se connecter", command=self.verifier_connexion, bg="blue", fg="white", font=("Arial", 14)).pack(pady=20)

    def verifier_connexion(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        try:
            if username == "admin" and password == "1234":
                self.root.destroy()
                root_dash = Tk()
                Dashbaord(root_dash)
                root_dash.mainloop()
            else:
                messagebox.showerror("Erreur", "Identifiants incorrects")

        except Exception as e:
            messagebox.showerror("Erreur", str(e))

if __name__ == "__main__":
    root = Tk()
    app = Login(root)
    root.mainloop()
