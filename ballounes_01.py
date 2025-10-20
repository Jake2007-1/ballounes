import tkinter as tk

#self est juste un nom de variable, il pourrait etre n'importe quoi mais la convention est self
class Vue():
    def __init__(self, parent, largeur, hauteur):
        self.parent = parent
        self.largeur = largeur
        self.hauteur = hauteur
        self.root = tk.Tk()
        self.cree_interface()

    def cree_interface(self):
        self.cadre_principal = tk.Frame(self.root)
        self.cadre_principal.pack()
        self.cadre_outils = tk.Frame(self.cadre_principal)
        self.cadre_outils.pack(side="right")
        self.point = tk.Label(self.cadre_outils, text = "0")
        self.point.pack()
        self.btn = tk.Button(self.cadre_outils, text = "Démarer")
        self.btn.pack(side="right")
        self.btn.bind("<Button>",self.demarrer_partie)
        self.cadre_jeu = tk.Frame(self.cadre_principal)
        self.cadre_jeu.pack(side="right")
        self.canvas = tk.Canvas(self.cadre_jeu, width=self.largeur,
                                                height=self.hauteur,
                                                bg="lightblue")
        self.canvas.pack()
    
    def demarrer_partie(self):
        self.parent.demarrer_partie()
    
    def afficher_partie(self, modele):
        pass
        
class Modele():
    def __init__(self, parent, largeur, hauteur):
        self.parent = parent
        self.largeur = largeur
        self.hauteur = hauteur
        self.points = None
        self.ballounes = []
    
    def demarrer_partie(self, evt):
        self.points = 0
        self.ballounes = []
    
    def jouer_coup(self):
        pass
        
        

class Controleur():
    def __init__(self):
        self.vue = Vue(self, largeur=800, hauteur=600) # je passe self pour que la vue puisse me parler au besoin
        self.modele = Modele(self, largeur=800, hauteur=600)
        self.vue.root.mainloop()
    
    def demarrer_partie(self, evt):
        self.modele.demarrer_partie()
        self.boucler_partie()

    def boucler_partie(self):
        self.modele.jouer_coup()
        self.vue.afficher_partie(self.modele)
        self.vue.root.after(50, self.boucler_partie)


if __name__ == "__main__" :
    c = Controleur()
    