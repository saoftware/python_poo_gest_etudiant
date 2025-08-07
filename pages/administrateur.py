import os, subprocess, bcrypt
from tkinter import *
from tkinter import ttk, messagebox

from personne import Personne

class Administrateur(Personne):
    def __init__(self, root):
        super().__init__()
        self.root = root
        self.utilisateurs_temp = []
        self.compteur_matricule = 1  # Pour générer des matricules uniques

        # Obtenir la taille de l'écran
        self.largeur_ecran = self.root.winfo_screenwidth()
        self.hauteur_ecran = self.root.winfo_screenheight()

        # Réduire légèrement la hauteur pour ne pas cacher la barre des tâches
        self.largeur = self.largeur_ecran
        self.hauteur = self.hauteur_ecran - 80

        # Coller la fenêtre en haut à gauche sans marge
        self.position_x = -10
        self.position_y = 0

        # Configurer la fenêtre principale
        self.root.title("Gestion des utilisateurs")
        self.root.geometry(f"{self.largeur}x{self.hauteur}+{self.position_x}+{self.position_y}")
        self.root.config(bg="white")
        self.root.resizable(False, False)

        # === Formulaires ===
        form_frame = Frame(self.root, bg="white", bd=2, relief=RIDGE)
        form_frame.place(x=30, y=30, width=650, height=300)

        Label(form_frame, text="Nom", font=("Arial", 12), bg="white").grid(row=0, column=0, sticky=W, padx=5, pady=5)
        self.nom_entry = Entry(form_frame, font=("Arial", 12))
        self.nom_entry.grid(row=0, column=1, padx=5, pady=5)

        Label(form_frame, text="Prénom", font=("Arial", 12), bg="white").grid(row=1, column=0, sticky=W, padx=5, pady=5)
        self.prenom_entry = Entry(form_frame, font=("Arial", 12))
        self.prenom_entry.grid(row=1, column=1, padx=5, pady=5)

        Label(form_frame, text="Téléphone", font=("Arial", 12), bg="white").grid(row=2, column=0, sticky=W, padx=5,
                                                                                 pady=5)
        self.telephone_entry = Entry(form_frame, font=("Arial", 12))
        self.telephone_entry.grid(row=2, column=1, padx=5, pady=5)

        Label(form_frame, text="Email", font=("Arial", 12), bg="white").grid(row=3, column=0, sticky=W, padx=5, pady=5)
        self.email_entry = Entry(form_frame, font=("Arial", 12))
        self.email_entry.grid(row=3, column=1, padx=5, pady=5)

        Label(form_frame, text="Rôle", font=("Arial", 12), bg="white").grid(row=4, column=0, sticky=W, padx=5, pady=5)
        self.role_combo = ttk.Combobox(form_frame, values=["Administrateur", "Professeur", "Utilisateur"],
                                       font=("Arial", 12), state="readonly")
        self.role_combo.grid(row=4, column=1, padx=5, pady=5)
        self.role_combo.current(0)

        Label(form_frame, text="Nom d'utilisateur", font=("Arial", 12), bg="white").grid(row=5, column=0, sticky=W,
                                                                                         padx=5, pady=5)
        self.username_entry = Entry(form_frame, font=("Arial", 12))
        self.username_entry.grid(row=5, column=1, padx=5, pady=5)

        Label(form_frame, text="Mot de passe", font=("Arial", 12), bg="white").grid(row=6, column=0, sticky=W, padx=5,
                                                                                    pady=5)
        self.password_entry = Entry(form_frame, font=("Arial", 12), show="*")
        self.password_entry.grid(row=6, column=1, padx=5, pady=5)

        Button(form_frame, text="Ajouter", command=self.ajouter_utilisateur,
               font=("Arial", 12), bg="#4CAF50", fg="white").grid(row=7, column=0, columnspan=2, pady=10)

        # === Boutons ===
        self.create_action_buttons()

        # === Table ===
        self.create_table()

        self.tree.bind("<ButtonRelease-1>", self.on_tree_select)
        self.afficher_utilisateurs()


    def create_action_buttons(self):
        form_frame = Frame(self.root, bg="white", bd=2, relief=RIDGE)
        form_frame.place(x=420, y=270, width=250, height=55)
        Button(form_frame, text="Mettre à jour", command=self.mettre_a_jour_utilisateur,
               font=("Arial", 12), bg="#009688", fg="white").grid(row=1, column=0, padx=17, pady=10)
        Button(form_frame, text="Supprimer", command=self.supprimer_utilisateur,
               font=("Arial", 12), bg="#f44336", fg="white").grid(row=1, column=1, padx=5, pady=10)

        retour_frame = Frame(self.root, bg="white", bd=2, relief=RIDGE)
        retour_frame.place(x=790, y=270, width=240, height=60)
        Button(retour_frame, text="Retour au tableau de bord",
               command=self.retour_tableau_de_bord,
               font=("Arial", 12), bg="orange", fg="white").grid(row=0, column=2, padx=15, pady=10)

        search_frame = Frame(self.root, bg="white", bd=2, relief=RIDGE)
        search_frame.place(x=1050, y=270, width=450, height=60)
        Label(search_frame, text="Rechercher ici :", font=("Arial", 12), bg="white").grid(row=0, column=0, sticky=W, padx=5,
                                                                                          pady=10)
        self.recherche_entry = Entry(search_frame, font=("Arial", 12), width=20)
        self.recherche_entry.grid(row=0, column=1, padx=5, pady=10)
        Button(search_frame, text="Rechercher", command=self.rechercher_utilisateur,
               font=("Arial", 12), bg="#2196F3", fg="white").grid(row=0, column=2, padx=5, pady=10)

    def executer_module(self, nom_fichier):
        """
        Exécute un fichier Python dans le dossier de manière relative
        """
        base_dir = os.path.dirname(__file__)
        racine_projet = os.path.abspath(os.path.join(base_dir))
        chemin_script = os.path.join(racine_projet, nom_fichier)

        if os.path.exists(chemin_script):
            subprocess.run(["python", chemin_script])
        else:
            print(f"Fichier introuvable : {chemin_script}")
            
    # Fonction afficher l'interface utilisateur
    def retour_tableau_de_bord(self):
        self.quitter()
        self.app = self.executer_module("dashbaord.py")

    def quitter(self):
        self.root.destroy()
        
    def create_table(self):
        self.tree = ttk.Treeview(
            self.root,
            columns=("ID", "Nom", "Prénom", "Téléphone", "Email", "Rôle", "Username"),
            show="headings"
        )
        self.tree.place(x=30, y=350, width=1470, height=430)
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
            self.tree.column(col, anchor=CENTER)

        scroll_x = Scrollbar(self.root, orient=HORIZONTAL, command=self.tree.xview)
        scroll_y = Scrollbar(self.root, orient=VERTICAL, command=self.tree.yview)
        scroll_x.place(x=30, y=780, width=1470)
        scroll_y.place(x=1500, y=350, height=430)
        self.tree.configure(xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)

    def ajouter_utilisateur(self):
        nom = self.nom_entry.get()
        prenom = self.prenom_entry.get()
        telephone = self.telephone_entry.get()
        email = self.email_entry.get()
        role = self.role_combo.get()
        username = self.username_entry.get()
        password = self.password_entry.get()

        if not all([nom, prenom, telephone, email, username, password]):
            messagebox.showerror("Erreur", "Tous les champs sont obligatoires.")
            return

        hashed_pw = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
        matricule = f"MAT-{self.compteur_matricule:04d}"
        self.compteur_matricule += 1

        utilisateur = {
            "matricule": matricule,
            "nom": nom,
            "prenom": prenom,
            "telephone": telephone,
            "email": email,
            "role": role,
            "username": username,
            "password": hashed_pw,
        }

        self.utilisateurs_temp.append(utilisateur)
        self.vider_champs()
        self.afficher_utilisateurs()
        messagebox.showinfo("Succès", f"Utilisateur {nom} ajouté.")

    def afficher_utilisateurs(self):
        self.tree.delete(*self.tree.get_children())
        for user in self.utilisateurs_temp:
            self.tree.insert("", END, values=(
                user["matricule"], user["nom"], user["prenom"], user["telephone"],
                user["email"], user["role"], user["username"]
            ))

    def on_tree_select(self, event):
        selected = self.tree.focus()
        if selected:
            values = self.tree.item(selected, "values")
            self.selected_matricule = values[0]
            self.nom_entry.delete(0, END)
            self.nom_entry.insert(0, values[1])
            self.prenom_entry.delete(0, END)
            self.prenom_entry.insert(0, values[2])
            self.telephone_entry.delete(0, END)
            self.telephone_entry.insert(0, values[3])
            self.email_entry.delete(0, END)
            self.email_entry.insert(0, values[4])
            self.role_combo.set(values[5])
            self.username_entry.delete(0, END)
            self.username_entry.insert(0, values[6])
            self.password_entry.delete(0, END)

    def mettre_a_jour_utilisateur(self):
        if not hasattr(self, "selected_matricule"):
            messagebox.showerror("Erreur", "Aucun utilisateur sélectionné.")
            return

        for user in self.utilisateurs_temp:
            if user["matricule"] == self.selected_matricule:
                user["nom"] = self.nom_entry.get()
                user["prenom"] = self.prenom_entry.get()
                user["telephone"] = self.telephone_entry.get()
                user["email"] = self.email_entry.get()
                user["role"] = self.role_combo.get()
                user["username"] = self.username_entry.get()
                break

        self.afficher_utilisateurs()
        self.vider_champs()
        messagebox.showinfo("Succès", "Utilisateur mis à jour.")

    def supprimer_utilisateur(self):
        if not hasattr(self, "selected_matricule"):
            messagebox.showerror("Erreur", "Aucun utilisateur sélectionné.")
            return

        self.utilisateurs_temp = [u for u in self.utilisateurs_temp if u["matricule"] != self.selected_matricule]
        self.afficher_utilisateurs()
        self.vider_champs()
        messagebox.showinfo("Succès", "Utilisateur supprimé.")

    def rechercher_utilisateur(self):
        query = self.recherche_entry.get().lower()
        results = [
            u for u in self.utilisateurs_temp
            if query in u["nom"].lower()
            or query in u["prenom"].lower()
            or query in u["username"].lower()
        ]

        self.tree.delete(*self.tree.get_children())
        for user in results:
            self.tree.insert("", END, values=(
                user["matricule"], user["nom"], user["prenom"], user["telephone"],
                user["email"], user["role"], user["username"]
            ))

    def vider_champs(self):
        self.nom_entry.delete(0, END)
        self.prenom_entry.delete(0, END)
        self.telephone_entry.delete(0, END)
        self.email_entry.delete(0, END)
        self.username_entry.delete(0, END)
        self.password_entry.delete(0, END)
        self.role_combo.current(0)
        self.selected_matricule = None


# Lancement de l'application
if __name__ == "__main__":
    root = Tk()
    app = Administrateur(root)
    root.mainloop()
