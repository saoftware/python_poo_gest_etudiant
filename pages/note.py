import os
import subprocess
from tkinter import *
from tkinter import ttk, messagebox
import openpyxl
from openpyxl.styles import Font

# Simulation des données locales
notes = []
etudiants = [(1, "Alice Dupont"), (2, "Jean Martin"), (3, "Lucie Bernard")]
matieres = [(1, "Maths"), (2, "Physique"), (3, "Chimie")]

class Note:
    def __init__(self, root):
        self.root = root

        self.largeur_ecran = self.root.winfo_screenwidth()
        self.hauteur_ecran = self.root.winfo_screenheight() - 80
        self.largeur = self.largeur_ecran
        self.hauteur = self.hauteur_ecran
        self.position_x = -10
        self.position_y = 0

        self.root.title("Gestion des notes")
        self.root.geometry(f"{self.largeur}x{self.hauteur}+{self.position_x}+{self.position_y}")
        self.root.config(bg="white")
        self.root.resizable(False, False)

        form_frame = Frame(self.root, bg="white", bd=2, relief=RIDGE)
        form_frame.place(x=30, y=30, width=520, height=280)

        Label(form_frame, text="Étudiant:", bg="white", font=("Arial", 12)).grid(row=0, column=0, sticky=W, padx=10, pady=10)
        self.etudiant_cb = ttk.Combobox(form_frame, font=("Arial", 12), state="readonly")
        self.etudiant_cb.grid(row=0, column=1, padx=10, pady=10)

        Label(form_frame, text="Matière:", bg="white", font=("Arial", 12)).grid(row=1, column=0, sticky=W, padx=10, pady=10)
        self.matiere_cb = ttk.Combobox(form_frame, font=("Arial", 12), state="readonly")
        self.matiere_cb.grid(row=1, column=1, padx=10, pady=10)

        Label(form_frame, text="Contrôle:", bg="white", font=("Arial", 12)).grid(row=2, column=0, sticky=W, padx=10, pady=10)
        self.controle_entry = Entry(form_frame, font=("Arial", 12))
        self.controle_entry.grid(row=2, column=1, padx=10, pady=10)

        Label(form_frame, text="TP:", bg="white", font=("Arial", 12)).grid(row=3, column=0, sticky=W, padx=10, pady=10)
        self.tp_entry = Entry(form_frame, font=("Arial", 12))
        self.tp_entry.grid(row=3, column=1, padx=10, pady=10)

        Label(form_frame, text="Examen:", bg="white", font=("Arial", 12)).grid(row=4, column=0, sticky=W, padx=10, pady=10)
        self.examen_entry = Entry(form_frame, font=("Arial", 12))
        self.examen_entry.grid(row=4, column=1, padx=10, pady=10)

        Button(form_frame, text="Ajouter", command=self.ajouter_note, bg="#4CAF50", fg="white", font=("Arial", 12)).grid(row=5, column=0, columnspan=2, pady=15)

        Button(text="Mettre à jour", command=self.mettre_a_jour_note, font=("Arial", 12), bg="#009688", fg="white").place(x=330, y=265, width=100, height=35)
        Button(text="Supprimer", command=self.supprimer_note, font=("Arial", 12), bg="#f44336", fg="white").place(x=440, y=265, width=100, height=35)

        Button(text="Retour au tableau de bord", command=self.retour_tableau_de_bord, font=("Arial", 12), bg="orange", fg="white").place(x=820, y=265, width=200, height=35)

        self.recherche_entry = Entry(self.root, font=("Arial", 12))
        self.recherche_entry.place(x=1050, y=265, width=250, height=30)
        Button(text="Rechercher", command=self.rechercher_note, font=("Arial", 12), bg="#2196F3", fg="white").place(x=1310, y=265, width=150, height=30)

        self.tree = ttk.Treeview(self.root, columns=("ID", "Etudiant", "Matiere", "Controle", "TP", "Examen", "Coef", "Moyenne", "Ponderee"), show="headings")
        self.tree.place(x=30, y=350, width=1480, height=400)
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=140, anchor=CENTER)

        self.tree.bind("<ButtonRelease-1>", self.remplir_champs_selection)

        self.charger_comboboxes()
        self.afficher_notes()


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
            
    def charger_comboboxes(self):
        self.etudiant_cb["values"] = [e[1] for e in etudiants]
        self.matiere_cb["values"] = [m[1] for m in matieres]

    # Fonction afficher l'interface utilisateur
    def retour_tableau_de_bord(self):
        self.quitter()
        self.app = self.executer_module("dashbaord.py")

    def quitter(self):
        self.root.destroy()
        
    def ajouter_note(self):
        try:
            eid = etudiants[self.etudiant_cb.current()][0]
            mid = matieres[self.matiere_cb.current()][0]
            controle = float(self.controle_entry.get())
            tp = float(self.tp_entry.get())
            examen = float(self.examen_entry.get())
            note_id = len(notes) + 1
            notes.append((note_id, eid, mid, controle, tp, examen))
            self.afficher_notes()
            self.vider_champs()
            messagebox.showinfo("Succès", "Note ajoutée.")
        except:
            messagebox.showerror("Erreur", "Champs invalides")

    def afficher_notes(self):
        self.tree.delete(*self.tree.get_children())
        for n in notes:
            eid = next(e[1] for e in etudiants if e[0] == n[1])
            mid = next(m[1] for m in matieres if m[0] == n[2])
            coef = 3
            moyenne = round((n[3] + n[4] + n[5]) / 3, 2)
            ponderee = round(moyenne * coef, 2)
            self.tree.insert("", END, values=(n[0], eid, mid, n[3], n[4], n[5], coef, moyenne, ponderee))

    def remplir_champs_selection(self, event):
        selected = self.tree.focus()
        if not selected:
            return
        values = self.tree.item(selected, "values")
        self.selected_id = int(values[0])
        self.etudiant_cb.set(values[1])
        self.matiere_cb.set(values[2])
        self.controle_entry.delete(0, END)
        self.controle_entry.insert(0, values[3])
        self.tp_entry.delete(0, END)
        self.tp_entry.insert(0, values[4])
        self.examen_entry.delete(0, END)
        self.examen_entry.insert(0, values[5])

    def mettre_a_jour_note(self):
        if not hasattr(self, "selected_id"):
            messagebox.showerror("Erreur", "Sélectionnez une note")
            return
        for i, note in enumerate(notes):
            if note[0] == self.selected_id:
                eid = etudiants[self.etudiant_cb.current()][0]
                mid = matieres[self.matiere_cb.current()][0]
                controle = float(self.controle_entry.get())
                tp = float(self.tp_entry.get())
                examen = float(self.examen_entry.get())
                notes[i] = (note[0], eid, mid, controle, tp, examen)
                break
        self.afficher_notes()
        self.vider_champs()

    def supprimer_note(self):
        global notes
        notes = [n for n in notes if n[0] != self.selected_id]
        self.afficher_notes()
        self.vider_champs()

    def rechercher_note(self):
        recherche = self.recherche_entry.get().lower()
        self.tree.delete(*self.tree.get_children())
        for n in notes:
            etu = next(e[1] for e in etudiants if e[0] == n[1])
            mat = next(m[1] for m in matieres if m[0] == n[2])
            if recherche in etu.lower() or recherche in mat.lower():
                moyenne = round((n[3] + n[4] + n[5]) / 3, 2)
                ponderee = round(moyenne * 3, 2)
                self.tree.insert("", END, values=(n[0], etu, mat, n[3], n[4], n[5], 3, moyenne, ponderee))

    def exporter_notes_excel(self):
        os.makedirs("Exports/Sans_bd/Notes", exist_ok=True)
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = "Notes"
        headers = ["ID", "Étudiant", "Matière", "Contrôle", "TP", "Examen", "Coéfficient", "Moyenne", "Note pondérée"]
        for col_num, header in enumerate(headers, 1):
            cell = ws.cell(row=1, column=col_num, value=header)
            cell.font = Font(bold=True)

        for i, item in enumerate(self.tree.get_children(), start=2):
            for j, val in enumerate(self.tree.item(item, "values"), start=1):
                ws.cell(row=i, column=j, value=val)

        try:
            export_path = "../../../Exports/Sans_bd/Notes/notes_export_sans_bd.xlsx"
            wb.save(export_path)
            messagebox.showinfo("Export réussi", f"Fichier enregistré dans :\n{export_path}")
        except Exception as e:
            messagebox.showerror("Erreur", str(e))


    def vider_champs(self):
        self.controle_entry.delete(0, END)
        self.tp_entry.delete(0, END)
        self.examen_entry.delete(0, END)
        self.etudiant_cb.set("")
        self.matiere_cb.set("")

if __name__ == '__main__':
    root = Tk()
    app = Note(root)
    root.mainloop()
