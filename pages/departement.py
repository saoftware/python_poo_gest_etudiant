import os
import subprocess
from tkinter import *
from tkinter import ttk, messagebox


class Departement:
    def __init__(self, root):
        self.root = root

        self.departements = []  # Liste locale pour stocker les départements
        self.id_counter = 1     # Pour générer des ID uniques

        # Dimensions de la fenêtre
        self.largeur_ecran = self.root.winfo_screenwidth()
        self.hauteur_ecran = self.root.winfo_screenheight() - 80
        self.position_x = -10
        self.position_y = 0

        self.root.title("Gestion des départements")
        self.root.geometry(f"{self.largeur_ecran}x{self.hauteur_ecran}+{self.position_x}+{self.position_y}")
        self.root.config(bg="white")
        self.root.resizable(False, False)

        # === Formulaire ===
        form_input = Frame(self.root, bg="white", bd=2, relief=RIDGE)
        form_input.place(x=30, y=30, width=370, height=700)

        Label(form_input, text="Nom du département", font=("Arial", 12), bg="white").grid(row=0, column=0, sticky=W, padx=5, pady=5)
        self.nom_entry = Entry(form_input, font=("Arial", 12))
        self.nom_entry.grid(row=0, column=1, padx=5, pady=5)

        Button(form_input, text="Ajouter", command=self.ajouter_departement,
               font=("Arial", 12), bg="#4CAF50", fg="white").grid(row=1, column=0, columnspan=2, pady=10)

        # === Actions ===
        form_actions = Frame(self.root, bg="white", bd=2, relief=RIDGE)
        form_actions.place(x=110, y=230, width=250, height=55)

        Button(form_actions, text="Mettre à jour", command=self.mettre_a_jour_departement,
               font=("Arial", 12), bg="#009688", fg="white").grid(row=0, column=0, padx=15, pady=10)
        Button(form_actions, text="Supprimer", command=self.supprimer_departement,
               font=("Arial", 12), bg="#f44336", fg="white").grid(row=0, column=1, padx=5, pady=10)

        # === Retour ===
        form_frame = Frame(self.root, bg="white", bd=2, relief=RIDGE)
        form_frame.place(x=420, y=30, width=250, height=60)
        Button(form_frame, text="Retour au tableau de bord",
               command=self.retour_tableau_de_bord,
               font=("Arial", 12), bg="orange", fg="white").grid(row=0, column=2, padx=15, pady=10)

        # === Recherche ===
        search_frame = Frame(self.root, bg="white", bd=2, relief=RIDGE)
        search_frame.place(x=1050, y=30, width=450, height=60)

        Label(search_frame, text="Rechercher ici :", font=("Arial", 12), bg="white").grid(row=0, column=0, sticky=W, padx=5, pady=10)
        self.recherche_entry = Entry(search_frame, font=("Arial", 12), width=20)
        self.recherche_entry.grid(row=0, column=1, padx=5, pady=10)
        Button(search_frame, text="Rechercher", command=self.rechercher_departement,
               font=("Arial", 12), bg="#2196F3", fg="white").grid(row=0, column=2, padx=5, pady=10)

        # === Tableau ===
        self.tree = ttk.Treeview(self.root, columns=("ID", "Nom"), show="headings")
        self.tree.place(x=420, y=120, width=1080, height=610)

        self.tree.heading("ID", text="ID")
        self.tree.heading("Nom", text="Nom")
        self.tree.column("ID", width=50, anchor="center")
        self.tree.column("Nom", width=150, anchor="center")

        scroll_x = Scrollbar(self.root, orient=HORIZONTAL, command=self.tree.xview)
        scroll_y = Scrollbar(self.root, orient=VERTICAL, command=self.tree.yview)
        scroll_x.place(x=420, y=730, width=1080)
        scroll_y.place(x=1500, y=120, height=610)
        self.tree.configure(xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
        self.tree.bind("<ButtonRelease-1>", self.on_tree_select)

        self.afficher_departements()

    def executer_module(self, nom_fichier):
        """
        Exécute un fichier Python dans le dossier 'modules/pages' de manière relative
        """
        base_dir = os.path.dirname(__file__)
        racine_projet = os.path.abspath(os.path.join(base_dir))
        chemin_script = os.path.join(racine_projet, nom_fichier)

        if os.path.exists(chemin_script):
            subprocess.run(["python", chemin_script])
        else:
            print(f"Fichier introuvable : {chemin_script}")
            
    def ajouter_departement(self):
        nom = self.nom_entry.get().strip()
        if not nom:
            messagebox.showerror("Erreur", "Veuillez entrer le nom du département.")
            return
        for d in self.departements:
            if d["nom"].lower() == nom.lower():
                messagebox.showerror("Erreur", "Ce département existe déjà.")
                return
        self.departements.append({"id": self.id_counter, "nom": nom})
        self.id_counter += 1
        self.vider_champs()
        self.afficher_departements()
        messagebox.showinfo("Succès", "Département ajouté.")

    # Fonction afficher l'interface utilisateur
    def retour_tableau_de_bord(self):
        self.quitter()
        self.app = self.executer_module("dashbaord.py")

    def quitter(self):
        self.root.destroy()
        
    def afficher_departements(self):
        self.tree.delete(*self.tree.get_children())
        for dept in self.departements:
            self.tree.insert("", END, values=(dept["id"], dept["nom"]))

    def supprimer_departement(self):
        selected = self.tree.focus()
        if not selected:
            messagebox.showwarning("Alerte", "Sélectionnez un département.")
            return
        values = self.tree.item(selected, "values")
        dept_id = int(values[0])
        confirmation = messagebox.askyesno("Confirmation", "Voulez-vous vraiment supprimer ce département ?")
        if not confirmation:
            return
        self.departements = [d for d in self.departements if d["id"] != dept_id]
        self.afficher_departements()
        self.vider_champs()
        messagebox.showinfo("Succès", "Département supprimé.")

    def rechercher_departement(self):
        recherche = self.recherche_entry.get().strip().lower()
        self.tree.delete(*self.tree.get_children())
        for dept in self.departements:
            if recherche in dept["nom"].lower():
                self.tree.insert("", END, values=(dept["id"], dept["nom"]))

    def mettre_a_jour_departement(self):
        if not hasattr(self, "selected_id"):
            messagebox.showerror("Erreur", "Aucun département sélectionné.")
            return
        nouveau_nom = self.nom_entry.get().strip()
        if not nouveau_nom:
            messagebox.showerror("Erreur", "Le nom ne peut pas être vide.")
            return
        for dept in self.departements:
            if dept["id"] == self.selected_id:
                dept["nom"] = nouveau_nom
                break
        self.afficher_departements()
        self.vider_champs()
        messagebox.showinfo("Succès", "Département mis à jour.")

    def remplir_champs_selection(self):
        selected = self.tree.focus()
        if not selected:
            return
        values = self.tree.item(selected, "values")
        self.selected_id = int(values[0])
        self.nom_entry.delete(0, END)
        self.nom_entry.insert(0, values[1])

    def vider_champs(self):
        self.nom_entry.delete(0, END)
        if hasattr(self, "selected_id"):
            del self.selected_id

    def on_tree_select(self, event):
        self.remplir_champs_selection()


if __name__ == "__main__":
    root = Tk()
    app = Departement(root)
    root.mainloop()
