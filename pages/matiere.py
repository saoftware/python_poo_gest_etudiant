from tkinter import *
import os, subprocess
from tkinter import ttk, messagebox

class Matiere:
    def __init__(self, root):
        self.root = root

        self.matieres_temp = []  # Liste pour stocker les matières localement
        self.matiere_id_counter = 1  # Auto-incrémentation des ID

        # Obtenir la taille de l'écran
        self.largeur_ecran = self.root.winfo_screenwidth()
        self.hauteur_ecran = self.root.winfo_screenheight()

        self.largeur = self.largeur_ecran
        self.hauteur = self.hauteur_ecran - 80
        self.position_x = -10
        self.position_y = 0

        self.root.title("Gestion des matières")
        self.root.geometry(f"{self.largeur}x{self.hauteur}+{self.position_x}+{self.position_y}")
        self.root.config(bg="white")
        self.root.resizable(False, False)

        # === Formulaire ===
        form_input = Frame(self.root, bg="white", bd=2, relief=RIDGE)
        form_input.place(x=30, y=30, width=370, height=700)

        Label(form_input, text="Nom", font=("Arial", 12), bg="white").grid(row=0, column=0, sticky=W, padx=5, pady=5)
        self.nom_entry = Entry(form_input, font=("Arial", 12))
        self.nom_entry.grid(row=0, column=1, padx=5, pady=5)

        Label(form_input, text="Coéfficient", font=("Arial", 12), bg="white").grid(row=1, column=0, sticky=W, padx=5, pady=5)
        self.coefficient_ctrl_entry = Entry(form_input, font=("Arial", 12))
        self.coefficient_ctrl_entry.grid(row=1, column=1, padx=5, pady=5)

        Label(form_input, text="Coéfficient TP", font=("Arial", 12), bg="white").grid(row=2, column=0, sticky=W, padx=5, pady=5)
        self.coefficient_tp_entry = Entry(form_input, font=("Arial", 12))
        self.coefficient_tp_entry.grid(row=2, column=1, padx=5, pady=5)

        Label(form_input, text="Coéfficient Examen", font=("Arial", 12), bg="white").grid(row=3, column=0, sticky=W, padx=5, pady=5)
        self.coefficient_exam_entry = Entry(form_input, font=("Arial", 12))
        self.coefficient_exam_entry.grid(row=3, column=1, padx=5, pady=5)

        Button(form_input, text="Ajouter", command=self.ajouter_matiere,
               font=("Arial", 12), bg="#4CAF50", fg="white").grid(row=4, column=0, columnspan=2, pady=10)

        # === Actions ===
        form_actions = Frame(self.root, bg="white", bd=2, relief=RIDGE)
        form_actions.place(x=120, y=300, width=250, height=55)

        Button(form_actions, text="Mettre à jour", command=self.mettre_a_jour_matiere,
               font=("Arial", 12), bg="#009688", fg="white").grid(row=0, column=0, padx=15, pady=10)
        Button(form_actions, text="Supprimer", command=self.supprimer_matiere,
               font=("Arial", 12), bg="#f44336", fg="white").grid(row=0, column=1, padx=5, pady=10)

        # === Retour tableau de bord ===
        form_frame = Frame(self.root, bg="white", bd=2, relief=RIDGE)
        form_frame.place(x=420, y=30, width=250, height=60)
        Button(form_frame, text="Retour au tableau de bord", command=self.retour_tableau_de_bord,
               font=("Arial", 12), bg="orange", fg="white").grid(row=0, column=2, padx=15, pady=10)

        # === Recherche ===
        search_frame = Frame(self.root, bg="white", bd=2, relief=RIDGE)
        search_frame.place(x=1040, y=30, width=450, height=60)

        Label(search_frame, text="Rechercher ici :", font=("Arial", 12), bg="white").grid(row=0, column=0, sticky=W, padx=5, pady=10)
        self.recherche_entry = Entry(search_frame, font=("Arial", 12), width=20)
        self.recherche_entry.grid(row=0, column=1, padx=5, pady=10)
        Button(search_frame, text="Rechercher", command=self.rechercher_matiere,
               font=("Arial", 12), bg="#2196F3", fg="white").grid(row=0, column=2, padx=5, pady=10)

        # === Tableau Treeview ===
        tree_frame = Frame(self.root)
        tree_frame.place(x=420, y=120, width=1090, height=630)

        x_scroll = Scrollbar(tree_frame, orient=HORIZONTAL)
        x_scroll.pack(side=BOTTOM, fill=X)

        y_scroll = Scrollbar(tree_frame, orient=VERTICAL)
        y_scroll.pack(side=RIGHT, fill=Y)

        self.tree = ttk.Treeview(
            tree_frame,
            columns=("ID", "Nom", "Coefficient controle", "Coefficient TP", "Coefficient Examen"),
            show="headings",
            xscrollcommand=x_scroll.set,
            yscrollcommand=y_scroll.set
        )
        self.tree.pack(fill=BOTH, expand=1)
        x_scroll.config(command=self.tree.xview)
        y_scroll.config(command=self.tree.yview)

        self.tree.column("ID", width=80)
        self.tree.column("Nom", width=180)
        self.tree.column("Coefficient controle", width=200)
        self.tree.column("Coefficient TP", width=180)
        self.tree.column("Coefficient Examen", width=200)

        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
            self.tree.column(col, anchor=CENTER)

        self.tree.bind("<ButtonRelease-1>", self.on_tree_select)
        self.afficher_matieres()

    # Fonction afficher l'interface utilisateur
    def retour_tableau_de_bord(self):
        self.quitter()
        self.app = self.executer_module("dashbaord.py")

    def quitter(self):
        self.root.destroy()
        
    def ajouter_matiere(self):
        nom = self.nom_entry.get()
        coefficient_ctrl = self.coefficient_ctrl_entry.get()
        coefficient_tp = self.coefficient_tp_entry.get()
        coefficient_exam = self.coefficient_exam_entry.get()

        if not (nom and coefficient_ctrl and coefficient_tp and coefficient_exam):
            messagebox.showerror("Erreur", "Veuillez remplir tous les champs.")
            return

        nouvelle_matiere = {
            "id": self.matiere_id_counter,
            "nom": nom,
            "coefficient_ctrl": coefficient_ctrl,
            "coefficient_tp": coefficient_tp,
            "coefficient_exam": coefficient_exam
        }

        self.matieres_temp.append(nouvelle_matiere)
        self.matiere_id_counter += 1
        self.vider_champs()
        self.afficher_matieres()
        messagebox.showinfo("Succès", "Matière ajoutée.")

    def afficher_matieres(self):
        self.tree.delete(*self.tree.get_children())
        for matiere in self.matieres_temp:
            self.tree.insert("", END, values=(
                matiere["id"],
                matiere["nom"],
                matiere["coefficient_ctrl"],
                matiere["coefficient_tp"],
                matiere["coefficient_exam"]
            ))

    def supprimer_matiere(self):
        selected = self.tree.focus()
        if not selected:
            messagebox.showwarning("Alerte", "Sélectionnez une matière.")
            return

        matiere_id = int(self.tree.item(selected, "values")[0])
        confirmation = messagebox.askyesno("Confirmation", "Voulez-vous vraiment supprimer cette matière ?")
        if not confirmation:
            return

        self.matieres_temp = [m for m in self.matieres_temp if m["id"] != matiere_id]
        self.afficher_matieres()
        messagebox.showinfo("Succès", "Matière supprimée.")

    def rechercher_matiere(self):
        recherche = self.recherche_entry.get().lower()
        self.tree.delete(*self.tree.get_children())

        for matiere in self.matieres_temp:
            if recherche in matiere["nom"].lower():
                self.tree.insert("", END, values=(
                    matiere["id"],
                    matiere["nom"],
                    matiere["coefficient_ctrl"],
                    matiere["coefficient_tp"],
                    matiere["coefficient_exam"]
                ))

    def remplir_champs_selection(self):
        selected = self.tree.focus()
        if not selected:
            return
        values = self.tree.item(selected, "values")
        self.selected_id = int(values[0])

        self.nom_entry.delete(0, END)
        self.nom_entry.insert(0, values[1])

        self.coefficient_ctrl_entry.delete(0, END)
        self.coefficient_ctrl_entry.insert(0, values[2])

        self.coefficient_tp_entry.delete(0, END)
        self.coefficient_tp_entry.insert(0, values[3])

        self.coefficient_exam_entry.delete(0, END)
        self.coefficient_exam_entry.insert(0, values[4])

    def mettre_a_jour_matiere(self):
        if not hasattr(self, "selected_id"):
            messagebox.showerror("Erreur", "Aucune matière sélectionnée.")
            return

        for matiere in self.matieres_temp:
            if matiere["id"] == self.selected_id:
                matiere["nom"] = self.nom_entry.get()
                matiere["coefficient_ctrl"] = self.coefficient_ctrl_entry.get()
                matiere["coefficient_tp"] = self.coefficient_tp_entry.get()
                matiere["coefficient_exam"] = self.coefficient_exam_entry.get()
                break

        self.afficher_matieres()
        self.vider_champs()
        messagebox.showinfo("Succès", "Matière mise à jour.")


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
            
    def vider_champs(self):
        self.nom_entry.delete(0, END)
        self.coefficient_ctrl_entry.delete(0, END)
        self.coefficient_tp_entry.delete(0, END)
        self.coefficient_exam_entry.delete(0, END)

    def on_tree_select(self, event):
        self.remplir_champs_selection()


if __name__ == "__main__":
    root = Tk()
    app = Matiere(root)
    root.mainloop()
