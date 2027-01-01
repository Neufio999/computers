import random
import time
import os
import sys
if not (os.path.isfile(os.path.join(dossier, "anti_triche.py")) and os.path.isfile(os.path.join(dossier, "variables.py"))):
  raise ValueError("Erreur : les librairies anti_triche et variables sont introuvable")
import anti_triche
import variables
class __oxo:
  class jeu:
    @staticmethod
    def x(x):
      if x in (1, 4, 7):
        i = 1
      elif x in (2, 5, 8):
        i = 2
      elif x in (3, 6, 9):
        i = 3
      return i
    @staticmethod
    def l(x):
      if x in (1, 2, 3):
        l = 1
      elif x in (4, 5, 6):
        l = 2
      elif x in (7, 8, 9):
        l = 3
      return l
    @staticmethod
    def choix(l):
      a = l[0]
      s = l[1]
      d = l[2]
      f = l[3]
      g = l[4]
      h = l[5]
      j = l[6]
      k = l[7]
      z = l[8]
      while not i in l:
        print(f" {a} | {s} | {d} ")
        print(_)
        print(f" {f} | {g} | {h} ")
        print(_)
        print(f" {j} | {k} | {z} ")
        i = int(input("Quelle case choisis-tu ?"))
      return i
  @staticmethod
  def imposible():
    i = ["x", "o"]
    l = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    while not set(l).issubset({"X", "O"}):
      choix = ordinateur.oxo.jeu.choix(l)
      colones = ordinateur.oxo.jeu.x(choix)
      lignes = ordinateur.oxo.jeu.l(choix)
      l[choix - 1] = "x"
      if l[0] == l[1] and l[2] not in i:
        l[2] = "o"
      elif l[3] == l[4] and l[5] not in i:
        i[5] = "o"
      elif l[6] == l[7] and l[8] not in i:
        i[8] = "o"
      elif l[1] == l[2] and l[0] not in i:
        i[0] = "o"
      elif l[4] == l[5] and l[3] not in i:
        i[3] = "o"
      elif l[7] == l[8] and l[6] not in i:
        i[6] = "o"
      elif l[3] == l[4] and l[5] not in i:
        i[5] = "o"
class jeu_du_nombre:
  @staticmethod
  def avec_sys_anti_triche():
    infini = True
    gagner = False
    nombre_dev = 50
    arrondi = 0.5
    esseis = 0
    nombre_dev1 = 50
    nombre_dev2 = 50
    nombre_dev_dit = 50
    nombre_liste = []
    print("Je vais esseyer de deviner le nombre")
    print("que tu pense entre 0 et 100")
    print("J'ai 7 chance")
    input("Est-ce que tu as trouvé ton nombre?")
    while infini:
      nombre_liste.append(nombre_dev_dit)
      nombre_dev2 = nombre_dev
      print(nombre_dev_dit)
      plusmoins = input("plus, moins ou oui")
      if plusmoins == "oui":
        infini = False
        gagner = True
        print("J'ai gagné")
      else :
        print(esseis)
        if nombre_dev == 1:
          nombre_dev = 1
        else :
          nombre_dev1 = nombre_dev / 2
          nombre_dev = nombre_dev1
          if nombre_dev % 1 == 0.5:
            nombre_dev = nombre_dev1 - arrondi
            nombre_dev1 = nombre_dev
        nombre_dev2 = nombre_dev_dit
        if plusmoins == "plus":
          nombre_dev_dit = nombre_dev2 + nombre_dev
        if plusmoins == "moins":
          nombre_dev_dit = nombre_dev2 - nombre_dev
        esseis += 1
        if esseis == 7:
          infini = False
          print("Bravo tu as gagné")
          triche = anti_triche.nombre_0_100(nombre_liste)
          if triche == True:
            print("Tu as triché")
  @staticmethod
  def sans_sys_anti_triche():
    infini = True
    gagner = False
    nombre_dev = 50
    arrondi = 0.5
    esseis = 0
    nombre_dev1 = 50
    nombre_dev2 = 50
    nombre_dev_dit = 50
    nombre_liste = []
    print("Je vais esseyer de deviner le nombre")
    print("que tu pense entre 0 et 100")
    print("J'ai 7 chance")
    input("Est-ce que tu as trouvé ton nombre?")
    while infini:
      nombre_liste.append(nombre_dev_dit)
      nombre_dev2 = nombre_dev
      print(nombre_dev_dit)
      plusmoins = input("plus, moins ou oui")
      if plusmoins == "oui":
        infini = False
        gagner = True
        print("J'ai gagné")
      else :
        print(esseis)
        if nombre_dev == 1:
          nombre_dev = 1
        else :
          nombre_dev1 = nombre_dev / 2
          nombre_dev = nombre_dev1
          if nombre_dev % 1 == 0.5:
            nombre_dev = nombre_dev1 - arrondi
            nombre_dev1 = nombre_dev
        nombre_dev2 = nombre_dev_dit
        if plusmoins == "plus":
          nombre_dev_dit = nombre_dev2 + nombre_dev
        if plusmoins == "moins":
          nombre_dev_dit = nombre_dev2 - nombre_dev
        if esseis == 7:
          infini = False
          print("Bravo tu as gagné")
