import tkinter as tk

#self est juste un nom de variable, il pourrait etre n'importe quoi mais la convention est self
class Vue():
    def __init__(self, parent):
        self.parent = parent
        self.root = tk.Tk()
        
class Modele():
    def __init__(self, parent):
        self.parent = parent
        

class Controleur():
    def __init__(self):
        self.vue = Vue(self) # je passe self pour que la vue puisse me parler au besoin
        self.modele = Modele(self)


if __name__ == "__main__" :
    c = Controleur()
    