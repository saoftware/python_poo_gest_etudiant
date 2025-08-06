from tkinter import *
from tkinter import ttk, messagebox
import os, subprocess
import openpyxl
from openpyxl.styles import Font

from personne import Personne

# Classe Etudiant
class Etudiant(Personne):
    def __init__(self, root):
        self.root = root

        super().__init__("", "", "")

        self.etudiants = []
        self.id_counter = 1

        # Dimensions de la fenêtre
        self.largeur_ecran = self.root.winfo_screenwidth()
        self.hauteur_ecran = self.root.winfo_screenheight() - 80
        self.position_x = -10
        self.position_y = 0

        self.root.title("Gestion des étudiants")
        self.root.geometry(f"{self.largeur_ecran}x{self.hauteur_ecran}+{self.position_x}+{self.position_y}")
        self.root.config(bg="white")
        self.root.resizable(False, False)

        self.departements = ["Informatique", "Mathématiques", "Physique"]

        # === Formulaire ===
        form_frame = Frame(self.root, bg="white", bd=2, relief=RIDGE)
        form_frame.place(x=30, y=30, width=500, height=220)

        Label(form_frame, text="Matricule", bg="white").grid(row=0, column=0, sticky=W, padx=5, pady=5)
        self.matricule_entry = Entry(form_frame)
        self.matricule_entry.grid(row=0, column=1, padx=5, pady=5)

        Label(form_frame, text="Nom", bg="white").grid(row=1, column=0, sticky=W, padx=5, pady=5)
        self.nom_entry = Entry(form_frame)
        self.nom_entry.grid(row=1, column=1, padx=5, pady=5)

        Label(form_frame, text="Prénom", bg="white").grid(row=2, column=0, sticky=W, padx=5, pady=5)
        self.prenom_entry = Entry(form_frame)
        self.prenom_entry.grid(row=2, column=1, padx=5, pady=5)

        Label(form_frame, text="Niveau", bg="white").grid(row=3, column=0, sticky=W, padx=5, pady=5)
        self.niveau_entry = Entry(form_frame)
        self.niveau_entry.grid(row=3, column=1, padx=5, pady=5)

        Label(form_frame, text="Département", bg="white").grid(row=4, column=0, sticky=W, padx=5, pady=5)
        self.departement_combobox = ttk.Combobox(form_frame, values=self.departements, state="readonly")
        self.departement_combobox.grid(row=4, column=1, padx=5, pady=5)

        Button(form_frame, text="Ajouter", font=("Arial", 12), bg="#4CAF50", fg="white", command=self.ajouter).grid(row=5, column=0, columnspan=2, pady=10)

        # Boutons Mise à jour / Suppression
        form_frame2 = Frame(self.root, bg="white", bd=2, relief=RIDGE)
        form_frame2.place(x=310, y=190, width=210, height=50)

        Button(form_frame2, text="Mettre à jour", command=self.mettre_a_jour, font=("Arial", 12), bg="#009688", fg="white").grid(row=1, column=0, padx=5, pady=10)
        Button(form_frame2, text="Supprimer", command=self.supprimer, font=("Arial", 12), bg="#f44336", fg="white").grid(row=1, column=1, padx=5, pady=10)

        # Boutons Export et Retour
        form_frame3 = Frame(self.root, bg="white", bd=2, relief=RIDGE)
        form_frame3.place(x=815, y=195, width=230, height=60)

        Button(form_frame3, text="Retour au tableau de bord", command=self.retour_tableau_de_bord, font=("Arial", 12), bg="orange", fg="white").grid(row=0, column=0, padx=10, pady=10)

        # Recherche
        form_frame4 = Frame(self.root, bg="white", bd=2, relief=RIDGE)
        form_frame4.place(x=1050, y=195, width=450, height=60)

        Label(form_frame4, text="Rechercher ici :", font=("Arial", 12), bg="white").grid(row=0, column=0, sticky=W, padx=5, pady=10)

        self.recherche_entry = Entry(form_frame4, font=("Arial", 12), width=20)
        self.recherche_entry.grid(row=0, column=1, padx=5, pady=10)

        Button(form_frame4, text="Rechercher", command=self.rechercher_etudiant, font=("Arial", 12), bg="#2196F3", fg="white").grid(row=0, column=2, padx=5, pady=10)

        # === Tableau ===
        tree_frame = Frame(self.root)
        tree_frame.place(x=30, y=280, width=1485, height=480)

        x_scroll = Scrollbar(tree_frame, orient=HORIZONTAL)
        x_scroll.pack(side=BOTTOM, fill=X)

        y_scroll = Scrollbar(tree_frame, orient=VERTICAL)
        y_scroll.pack(side=RIGHT, fill=Y)

        self.tree = ttk.Treeview(
            tree_frame,
            columns=("ID", "Matricule", "Nom", "Prénom", "Niveau", "Département"),
            show="headings",
            xscrollcommand=x_scroll.set,
            yscrollcommand=y_scroll.set
        )
        self.tree.pack(fill=BOTH, expand=1)

        x_scroll.config(command=self.tree.xview)
        y_scroll.config(command=self.tree.yview)

        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100)

        self.tree.bind("<ButtonRelease-1>", self.selectionner)

    def executer_module(self, nom_fichier):
        """
        Exécute un fichier Python dans le dossier 'modules/pages' de manière relative
        """
        base_dir = os.path.dirname(__file__)
        racine_projet = os.path.abspath(os.path.join(base_dir, "..", '..'))
        chemin_script = os.path.join(racine_projet, "pages", "views", nom_fichier)

        if os.path.exists(chemin_script):
            subprocess.run(["python", chemin_script])
        else:
            print(f"Fichier introuvable : {chemin_script}")
    
    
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
              
    def ajouter(self):
        data = (
            self.matricule_entry.get(),
            self.nom_entry.get(),
            self.prenom_entry.get(),
            self.niveau_entry.get(),
            self.departement_combobox.get()
        )

        if not all(data):
            messagebox.showerror("Erreur", "Tous les champs sont requis.")
            return

        etudiant = {
            "id": self.id_counter,
            "matricule": data[0],
            "nom": data[1],
            "prenom": data[2],
            "niveau": data[3],
            "departement": data[4]
        }
        self.etudiants.append(etudiant)
        self.id_counter += 1
        self.vider()
        self.afficher_etudiants()
        messagebox.showinfo("Succès", "Étudiant ajouté.")

    def afficher_etudiants(self, liste=None):
        self.tree.delete(*self.tree.get_children())
        source = liste if liste is not None else self.etudiants
        for etu in source:
            self.tree.insert("", END, values=(etu["id"], etu["matricule"], etu["nom"], etu["prenom"], etu["niveau"], etu["departement"]))

    def selectionner(self, event):
        selected = self.tree.focus()
        if not selected:
            return
        values = self.tree.item(selected, "values")
        self.selected_id = int(values[0])

        self.matricule_entry.delete(0, END)
        self.nom_entry.delete(0, END)
        self.prenom_entry.delete(0, END)
        self.niveau_entry.delete(0, END)

        self.matricule_entry.insert(0, values[1])
        self.nom_entry.insert(0, values[2])
        self.prenom_entry.insert(0, values[3])
        self.niveau_entry.insert(0, values[4])
        self.departement_combobox.set(values[5])

    def mettre_a_jour(self):
        if not hasattr(self, "selected_id"):
            messagebox.showwarning("Erreur", "Aucun étudiant sélectionné.")
            return

        for etu in self.etudiants:
            if etu["id"] == self.selected_id:
                etu["matricule"] = self.matricule_entry.get()
                etu["nom"] = self.nom_entry.get()
                etu["prenom"] = self.prenom_entry.get()
                etu["niveau"] = self.niveau_entry.get()
                etu["departement"] = self.departement_combobox.get()
                break

        self.vider()
        self.afficher_etudiants()
        messagebox.showinfo("Succès", "Étudiant mis à jour.")

    def supprimer(self):
        if not hasattr(self, "selected_id"):
            messagebox.showwarning("Erreur", "Sélectionnez un étudiant.")
            return

        self.etudiants = [e for e in self.etudiants if e["id"] != self.selected_id]
        self.vider()
        self.afficher_etudiants()
        messagebox.showinfo("Succès", "Étudiant supprimé.")

    def rechercher_etudiant(self):
        recherche = self.recherche_entry.get().lower()
        resultats = [e for e in self.etudiants if recherche in e["nom"].lower() or recherche in e["prenom"].lower() or recherche in e["matricule"].lower() or recherche in e["niveau"].lower() or recherche in e["departement"].lower()]
        self.afficher_etudiants(resultats)

    def vider(self):
        self.matricule_entry.delete(0, END)
        self.nom_entry.delete(0, END)
        self.prenom_entry.delete(0, END)
        self.niveau_entry.delete(0, END)
        self.departement_combobox.set("")
        if hasattr(self, "selected_id"):
            del self.selected_id

    def exporter_etudiants_excel(self):
        os.makedirs("Exports/Sans_bd/Etudiants", exist_ok=True)
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = "Etudiants"

        headers = ["ID", "Matricule", "Nom", "Prénom", "Niveau", "Département"]
        for col_num, header in enumerate(headers, start=1):
            cell = ws.cell(row=1, column=col_num, value=header)
            cell.font = Font(bold=True)

        for row_index, etu in enumerate(self.etudiants, start=2):
            values = [etu["id"], etu["matricule"], etu["nom"], etu["prenom"], etu["niveau"], etu["departement"]]
            for col_index, value in enumerate(values, start=1):
                ws.cell(row=row_index, column=col_index, value=value)

        try:
            export_path = "../../../Exports/Sans_bd/Etudiants/etudiants_export_sans_bd.xlsx"
            wb.save(export_path)
            messagebox.showinfo("Export réussi", f"Fichier enregistré dans :\n{export_path}")
        except Exception as e:
            messagebox.showerror("Erreur", str(e))

if __name__ == "__main__":
    root = Tk()
    app = Etudiant(root)
    root.mainloop()
