import textwrap
import random
import time
import calendar
import os
import sys
_ = "———————————"
secs = time.time()
dossier = os.path.dirname(os.path.abspath(__file__))
sys.path.append(dossier)
if not (os.path.isfile(os.path.join(dossier, "anti_triche.py")) and os.path.isfile(os.path.join(dossier, "variables.py"))):
  raise ValueError("Erreur : les librairies anti_triche et variables sont introuvable")
import anti_triche
import variables
class ordinateur:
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
class jeu_du_nombre:
  @staticmethod
  def sept_chances():
    nombre = random.randint(0, 100)
    gagne = False
    for i in range(7):
      text = int(input(f"Essai {i+1}/7 | Nombre ? : "))
      if nombre == text:
        print("Tu as gagné !")
        gagne = True
        break
      elif nombre > text:
        print(f"Plus grand que {text}")
      else:
        print(f"Plus petit que {text}")
    if not gagne:
      print(f"Perdu ! Le nombre était {nombre}.")
  @staticmethod
  def infini_de_chances():
    nombre = random.randint(0, 100)
    infini = True
    while infini:
      text = int(input("Nombre ? : "))
      if nombre == text:
        print("Tu as gagné !")
        infini = False
      elif nombre > text:
        print(f"Plus grand que {text}")
      else:
        print(f"Plus petit que {text}")
class time_fonctions:
  class heure:
    @staticmethod
    def heure_minute_seconde():
      temps_local = time.localtime(secs)
      heure = time.strftime("%Hh%Mm%Ss", temps_local)
      return heure
    class date:
      @staticmethod
      def an():
        an = time.strftime("%Y")
        return an
      @staticmethod
      def jour_fr():
        jour = time.strftime("%A")
        if jour == "Monday":
          jour = "Lundi"
        elif jour == "Tuesday":
          jour = "Mardi"
        elif jour == "Wednesday":
          jour = "Mercredi"
        elif jour == "Thursday":
          jour = "Jeudi"
        elif jour == "Friday":
          jour = "Vendredi"
        elif jour == "Saturday":
          jour = "Samedi"
        elif jour == "Sunday":
          jour = "Dimanche"
        return jour
      @staticmethod
      def jour_en():
        jour = time.strftime("%A")
        return jour
      @staticmethod
      def date_jour_mois():
        jour_mois = time.strftime("%D%B")
        return jour_mois
    @staticmethod
    def date_complette():
      temps_local = time.localtime(secs)
      date_complete = time.strftime("%A %D %B %Y à %Hh%Mm%Ss", temps_local)
      return date_complete
    @staticmethod
    def jj_mm_aaaa():
      _ = "/"
      mois = time.strftime("%B")
      jour = time.strftime("%D")
      an = time.strftime("%Y")
      mois_en = {mois.lower(): index for index, mois in enumerate(calendar.month_name) if mois}
      nom_mois = mois
      moisc = mois_en.get(nom_mois.lower().strip())
      total = jour + _ + moisc + _ + an
      return total
  class chrono:
    class timer:
      class temps_montrer:
        @staticmethod
        def secondes(t):
          while not t == 0:
            time.sleep(1)
            t -= 1
            print(t + "secondes")
        @staticmethod
        def minutes(t):
          while not t == 0:
            time.sleep(60)
            t -= 1
            print(t + "minutes")
        @staticmethod
        def heures(t):
          while not t == 0:
            time.sleep(3600)
            t -= 1
            print(t + "heures")
        @staticmethod
        def jours(t):
          while not t == 0:
            q = 24 * 3600
            time.sleep(q)
            t -= 1
            print(t + "jours")
        @staticmethod
        def semaines(t):
          while not t == 0:
            q = 7 * 24 * 3600
            time.sleep(q)
            t -= 1
            print(t + "semaines")
        @staticmethod
        def minute_seconde(m, s):
          while not (m == 0 and s == 0):
            if s == 0:
              m -= 1
              s = 60
            time.sleep(1)
            s -= 1
            print(m + "m" + s + "s")
        @staticmethod
        def heure_minute(h, m):
          while not (h == 0 and m == 0):
            if m == 0:
              h-=1
              m = 60
            time.sleep(60)
            m -= 1
            print(h + "h" + m + "m")
        @staticmethod
        def heure_minute_seconde(h, m ,s):
          while not (h == 0 and m == 0 and s == 0):
            if s == 0:
              time.sleep(1)
              if m == 0 and not h == 0:
                h -= 1
                m = 60
              m -= 1
              s = 60
            else :
              time.sleep(1)
              s -= 1
            print(f"{h}h{m}m{s}s")
      class temp_non_montrer:
        @staticmethod
        def secondes(t):
          while not t == 0:
            time.sleep(1)
            t -= 1
          return True
        @staticmethod
        def minutes(t):
          while not t == 0:
            time.sleep(60)
            t -= 1
          return True
        @staticmethod
        def heures(t):
          while not t == 0:
            time.sleep(3600)
            t -= 1
          return True
        @staticmethod
        def jours(t):
          while not t == 0:
            q = 24 * 3600
            time.sleep(q)
            t -= 1
          return True
        @staticmethod
        def semaines(t):
          while not t == 0:
            q = 7 * 24 * 3600
            time.sleep(q)
            t -= 1
          return True
        @staticmethod
        def minute_seconde(m, s):
          while not (m == 0 and s == 0):
            if s == 0:
              m -= 1
              s = 60
            time.sleep(1)
            s -= 1
          return True
        @staticmethod
        def heure_minute(h, m):
          while not (h == 0 and m == 0):
            if m == 0:
              h-=1
              m = 60
            time.sleep(60)
            m -= 1
          return True
        @staticmethod
        def heure_minute_seconde(h, m ,s):
          while not (h == 0 and m == 0 and s == 0):
            if s == 0:
              time.sleep(1)
              if m == 0 and not h == 0:
                h -= 1
                m = 60
              m -= 1
              s = 60
            else :
              time.sleep(1)
              s -= 1
          return True