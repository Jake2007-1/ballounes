import tkinter as tk
import random as rd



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
        self.canvas.bind("<Button>", self.trouver_clic)
        self.canvas.pack()

    def trouver_clic(self, evt):
        tag = self.canvas.gettags("current")
        print("recu clic", tag)
        if tag:
            id = tag[1]
            self.parent.supprimer(id)
    
    def demarrer_partie(self, evt):
        self.parent.demarrer_partie()
    
    def afficher_partie(self, modele):
        self.canvas.delete("balloune")
        dist_y = 20
        dist_x = 12
        for i in modele.ballounes:
            self.canvas.create_oval(i.pos_x - dist_x, i.pos_y - dist_y, i.pos_x + dist_x, i.pos_y + dist_y, fill="red", tags=("balloune", i.id))

    

prochain_id = 0

def createur_id():
    global prochain_id 
    prochain_id += 1
    return "id_" + str(prochain_id)
        
class Balloune():
    def __init__(self, parent, pos_x, pos_y):
        self.parent = parent
        self.pos_x = pos_x
        self.pos_y = pos_y
        self.id = createur_id()
    
    def deplacer(self):
        self.pos_y -= 1
        

class Modele():
    def __init__(self, parent, largeur, hauteur):
        self.parent = parent
        self.largeur = largeur
        self.hauteur = hauteur
        self.delai_creation = 0
        self.delai_creation_max = 20
        self.points = None
        self.ballounes = []
    
    def demarrer_partie(self):
        self.points = 0
        self.ballounes = []

    def supprimer(self, id):
        mort = None
        for i in self.ballounes:
            if i.id == id:
                mort = i
        
        if mort:
            self.ballounes.remove(mort)
            
    
    def jouer_coup(self):
        self.cree_balloune()
        for i in self.ballounes:
            i.deplacer()

    
        
    def cree_balloune(self):
        
        if self.delai_creation == 0 :
            x = rd.randrange(self.largeur)
            balloune = Balloune(self, x , self.hauteur)
            self.ballounes.append(balloune)
            self.delai_creation = self.delai_creation_max
        else:
            self.delai_creation -= 1
            
        

class Controleur():
    def __init__(self):
        self.vue = Vue(self, largeur=800, hauteur=600) # je passe self pour que la vue puisse me parler au besoin
        self.modele = Modele(self, largeur=800, hauteur=600)
        self.vue.root.mainloop()
        print("Hello world") #ne vas pas ce faire jusqu'a temps que l'on ferme la mainloop(la fenetre)
    
    def demarrer_partie(self):
        self.modele.demarrer_partie()
        self.boucler_partie()

    def boucler_partie(self):
        self.modele.jouer_coup()
        self.vue.afficher_partie(self.modele)
        self.vue.root.after(50, self.boucler_partie)

    def supprimer(self, id):
        self.modele.supprimer(id)


if __name__ == "__main__" :
    c = Controleur()
    