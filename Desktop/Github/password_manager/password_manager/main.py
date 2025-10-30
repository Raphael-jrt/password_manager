import tkinter as tk
from tkinter import messagebox, simpledialog
from password_utils import (
    generate_password, generate_key, init_db,
    load_key, save_password, get_password
)

class PasswordManagerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestionnaire de mots de passe")

        # Initialisation de la base de données
        try:
            self.key = load_key()
        except FileNotFoundError:
            self.key = generate_key()
            init_db(self.key)

        # Interface
        self.label = tk.Label(root, text="Générateur de mots de passe")
        self.label.pack()

        self.generate_button = tk.Button(
            root, text="Générer un mot de passe",
            command=self.generate_and_show_password
        )
        self.generate_button.pack()

        self.save_button = tk.Button(
            root, text="Sauvegarder un mot de passe",
            command=self.save_password_dialog
        )
        self.save_button.pack()

        self.retrieve_button = tk.Button(
            root, text="Récupérer un mot de passe",
            command=self.retrieve_password_dialog
        )
        self.retrieve_button.pack()

    def generate_and_show_password(self):
        password = generate_password()
        messagebox.showinfo("Mot de passe généré", f"Votre mot de passe : {password}")

    def save_password_dialog(self):
        service = simpledialog.askstring("Service", "Nom du service :")
        username = simpledialog.askstring("Utilisateur", "Nom d'utilisateur :")
        password = simpledialog.askstring("Mot de passe", "Mot de passe (laisser vide pour en générer un) :")
        if not password:
            password = generate_password()
        save_password(service, username, password, self.key)
        messagebox.showinfo("Succès", "Mot de passe sauvegardé !")

    def retrieve_password_dialog(self):
        service = simpledialog.askstring("Service", "Nom du service :")
        password = get_password(service, self.key)
        if password:
            messagebox.showinfo(f"Mot de passe pour {service}", f"Mot de passe : {password}")
        else:
            messagebox.showerror("Erreur", "Service non trouvé.")

# Lancement de l'application
if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordManagerApp(root)
    root.mainloop()
