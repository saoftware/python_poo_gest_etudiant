from tkinter import *
from datetime import datetime
from PIL import Image, ImageTk
import sys
import os
from datetime import datetime
import subprocess
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..')))

class Dashbaord:
    def __init__(self, root):
        self.root = root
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
        self.root.title("Page d'administration")
        self.root.geometry(f"{self.largeur}x{self.hauteur}+{self.position_x}+{self.position_y}")
        self.root.config(bg="white")
        self.root.resizable(False, False)

        # Ajout d'un logo
        logo_path = self.get_asset_path("Logo_ifoad.png")
        
        # Charger l'image
        self.icon_title = ImageTk.PhotoImage(file=logo_path)
        logo_label = Label(self.root, image=self.icon_title, bg="white")
        logo_label.place(x=10, y=10, width=110, height=75)  # Ajuste selon la taille de ton image

        # === Texte centré ===
        titre_label = Label(
            self.root,
            text="Gestion de notes des étudiants",
            font=("times new roman", 35, 'bold'),
            bg="white"
        )
        titre_label.place(relx=0.5, y=20, anchor="n")

        # Bouton se déconnecter
        """btn_deconnecter = Button(self.root, text="Se déconnecter", command=self.deconnexion, font=("times new roman", 14, 'bold'), cursor="hand2", bg="red")
        btn_deconnecter.place(x=1360, y=30)"""
        
        # Label pour l'heure et la date
        self.label_heure = Label(self.root, font=("times new roman", 14, 'bold'), bg="black", fg="white")
        self.label_heure.place(x=0, y=95, relwidth=1, height=40)
        self.mettre_a_jour_heure()

        # Menu
        # Construire le chemin vers l'image
        menu_logo_path = self.get_asset_path("img_ds.jpg")
        
        # Charger et redimensionner l'image
        image = Image.open(menu_logo_path)
        image = image.resize((350, 100), Image.BOX)
        self.menu_logo = ImageTk.PhotoImage(image)
        
        menu_frame = Frame(self.root, bd=2, relief=RIDGE)
        menu_frame.place(x=0, y=135, width=300, height=800)
        
        label_menu_logo = Label(menu_frame, image=self.menu_logo)
        label_menu_logo.pack(side=TOP, fill=X)
        
        # Icone menu
        icon_menu = self.get_asset_path("side.png")
        
        # Charger l'image
        self.icon_menu = ImageTk.PhotoImage(file=icon_menu)
        label_menu = Label(menu_frame, text="Menu", font=("times new roman", 30, 'bold'), bg="orange")
        label_menu.pack(side=TOP, fill=X)
        
        # Boutons du menu
        btn_user = Button(menu_frame, text="Administrateurs", command=self.administrateur, image=self.icon_menu, padx=10, anchor="w", compound=LEFT, font=("times new roman", 20, 'bold'), bd=5, cursor="hand2", bg="white")
        btn_user.pack(side=TOP, fill=X)
        btn_dept = Button(menu_frame, text="Départements", command=self.departement, image=self.icon_menu, padx=10, anchor="w", compound=LEFT, font=("times new roman", 20, 'bold'), bd=5, cursor="hand2", bg="white")
        btn_dept.pack(side=TOP, fill=X)
        btn_note = Button(menu_frame, text="Matières", command=self.matiere, image=self.icon_menu, padx=10, anchor="w", compound=LEFT, font=("times new roman", 20, 'bold'), bd=5, cursor="hand2", bg="white")
        btn_note.pack(side=TOP, fill=X)
        btn_etudiant = Button(menu_frame, text="Etudiants", command=self.etudiant, image=self.icon_menu, padx=10, anchor="w", compound=LEFT, font=("times new roman", 20, 'bold'), bd=5, cursor="hand2", bg="white")
        btn_etudiant.pack(side=TOP, fill=X)
        btn_cours = Button(menu_frame, text="Notes", command=self.note, image=self.icon_menu, padx=10, anchor="w", compound=LEFT, font=("times new roman", 20, 'bold'), bd=5, cursor="hand2", bg="white")
        btn_cours.pack(side=TOP, fill=X)
        btn_quit = Button(menu_frame, text="Quitter", command=self.quitter, image=self.icon_menu, padx=10, anchor="w", compound=LEFT, font=("times new roman", 20, 'bold'), bd=5, cursor="hand2", bg="white")
        btn_quit.pack(side=TOP, fill=X)

        # Contenu
        self.total_dept = Label(self.root, text="Total départements\n[0]", bg="green", bd=10, relief=RAISED, fg="white", font=("goudy old style", 20, "bold"))
        self.total_dept.place(x=480, y=280, width=400, height=150)
        self.total_etudiant = Label(self.root, text="Total étutiants\n[0]", bg="orange", bd=10, relief=RAISED, fg="white", font=("goudy old style", 20, "bold"))
        self.total_etudiant.place(x=925, y=280, width=430, height=150)
        self.total_bilan_note = Label(self.root, text="Bilan des notes\n[0]", bg="purple", bd=10, relief=RAISED, fg="white", font=("goudy old style", 20, "bold"))
        self.total_bilan_note.place(x=480, y=490, width=880, height=150)

        # Footer
        label_footer = Label(self.root, text="Développé par Apollinaire DABIRE\t\tEmail : apollinaire.dabire12@yahoo.com\t\tTéléphone : +22671242123\t\tCopyright 2025", font=("times new roman", 12), bg="black", fg="white")
        label_footer.pack(side=BOTTOM, fill=X)


    def date_et_heure(self):
        # Obtenir la date et l'heure actuelles
        date_courante = datetime.now().strftime("%d-%m-%Y")
        heure_courante = datetime.now().strftime("%H:%M:%S")

        # Mettre à jour le label avec la date et l'heure
        return self.label_heure.config(f"{date_courante}-{heure_courante}")

    def retour_tableau_de_bord_bd(self):
        # Ferme la fenêtre actuelle
        self.quitter()

        # Calcul du chemin relatif vers le fichier dashboard
        base_dir = os.path.dirname(__file__)  # Chemin actuel (ex: /modules/pages/)
        root_dir = os.path.abspath(os.path.join(base_dir, "..", ".."))
        dash_path = os.path.join(root_dir, "pages", "dashbaord", "dashbaord_db.py")

        subprocess.run(["python", dash_path])

    def retour_tableau_de_bord(self):
        # Ferme la fenêtre actuelle
        self.quitter()

        # Calcul du chemin relatif vers le fichier dashboard
        base_dir = os.path.dirname(__file__)
        root_dir = os.path.abspath(os.path.join(base_dir, ".."))  # racine projet
        dash_path = os.path.join(root_dir, "pages", "dashbaord.py")

        # Exécute le fichier dashbaord.py
        subprocess.run(["python", dash_path])

    #  Centraliser la gestion des fichiers
    def get_asset_path(self, *paths):
        base_dir = os.path.dirname(__file__)
        root_dir = os.path.abspath(os.path.join(base_dir, ".."))
        return os.path.join(root_dir, "images", *paths)
    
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

    def mettre_a_jour_heure(self):
        if not self.label_heure:
            return  # Évite les erreurs si label_heure non défini

        date_courante = datetime.now().strftime("%d-%m-%Y")
        heure_courante = datetime.now().strftime("%H:%M:%S")
        self.label_heure.config(text=f"Bienvenu sur gestNotes\t\t Date : {date_courante}\t\t Heure : {heure_courante}")
        self.label_heure.after(1000, self.mettre_a_jour_heure)
        
    # Fonction quitter
    def quitter(self):
        self.root.destroy()
        
    def deconnexion(self):
        self.root.destroy()
        self.app = self.executer_module("login.py")
        
    def mettre_a_jour_heure(self):
        # Obtenir la date et l'heure actuelles
        date_courante = datetime.now().strftime("%d-%m-%Y")
        heure_courante = datetime.now().strftime("%H:%M:%S")

        # Mettre à jour le label avec la date et l'heure
        self.label_heure.config(text=f"Bienvenu sur gestNotes\t\t Date : {date_courante}\t\t Heure : {heure_courante}")

        # Reprogrammer la mise à jour toutes les 1000 ms (1 seconde)
        self.label_heure.after(1000, self.mettre_a_jour_heure)

    # Fonction afficher l'interface utilisateur
    def administrateur(self):
        self.quitter()
        self.app = self.executer_module("administrateur.py")

    # Fonction afficher l'interface departement
    def departement(self):
        self.quitter()
        self.app = self.executer_module("departement.py")
        
        
    # Fonction afficher l'interface matiere
    def matiere(self):
        self.quitter()
        self.app = self.executer_module("matiere.py")
        
        
    # Fonction afficher l'interface etudiant
    def etudiant(self):
        self.quitter()
        self.app = self.executer_module("etudiant.py")
        
        
    # Fonction afficher l'interface note
    def note(self):
        self.quitter()
        self.app = self.executer_module("note.py")
        

# Création de la fenêtre principale
if __name__ == "__main__":
    root = Tk()
    app = Dashbaord(root)
    root.mainloop()
