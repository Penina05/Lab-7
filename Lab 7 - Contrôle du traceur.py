# Lab 7 - Contrôle du traceur

from machine import Pin, PWM
from servo_translator import traduit 
import time

# Lire le fichier G-Code
def lire_gcode(fichier):
    try:
        with open(fichier, 'r') as f:
            lines = f.readlines()
        return lines
    
    except:
        print("Erreur : impossible de lire le fichier G-Code.")
        return []



#  Analyse d'une ligne G-Code
def analyser_ligne(ligne):
    ligne = ligne.strip()
    if ligne == "" or ligne.startswith(";"):
        return None  # ignorer les commentaires ou lignes vides

    parts = ligne.split()
    cmd_data = {"cmd": parts[0]}  # première lettre (ex: G1 ou M3)

    for part in parts[1:]:
        if part.startswith("S"):
            cmd_data["S"] = float(part[1:])
        elif part.startswith("E"):
            cmd_data["E"] = float(part[1:])
    print(f"\nCommandes:{cmd_data}")
    return cmd_data
  


# 3. Mouvement d'un servo (conversion angle → PWM)
def bouger_servo(servo, angle):
    try:
        duty = traduit(angle)
        servo.duty_u16(duty)
        time.sleep(0.05)  # petit délai pour stabiliser le mouvement
    except:
        print("Erreur de mouvement de servo à angle :", angle)


# 4. Interprétation et exécution des commandes
def interpreter_commande(cmd_data, servo_epaule, servo_coude, servo_poignet):
    cmd = cmd_data.get("cmd", "")

    if cmd == "G1":  # mouvement principal
        s = cmd_data.get("S", None)
        e = cmd_data.get("E", None)
        if s is not None:
            bouger_servo(servo_epaule, s)
        if e is not None:
            bouger_servo(servo_coude, e)
        time.sleep(0.2)

    elif cmd == "M3":  # stylo bas
        print("Stylo BAS (M3)")
        bouger_servo(servo_poignet, 30)  # position basse (≈30°)
        time.sleep(0.3)

    elif cmd == "M5":  # stylo haut
        print("Stylo HAUT (M5)")
        bouger_servo(servo_poignet, 0)  # position haute (0°)
        time.sleep(0.3)

    elif cmd == "M18":  # fin du programme
        print("Fin du programme G-Code.")
        servo_epaule.deinit()
        servo_coude.deinit()
        servo_poignet.deinit()


# Fonction principale
def main():
    # Initialisation des servos
    servo_epaule = PWM(Pin(0))
    servo_coude = PWM(Pin(1))
    servo_poignet = PWM(Pin(2))

    servo_epaule.freq(50)
    servo_coude.freq(50)
    servo_poignet.freq(50)

    # Lecture du fichier G-Code
    lines = lire_gcode("square.gcode")

    # Boucle d’interprétation
    for ligne in lines:
        cmd_data = analyser_ligne(ligne)
        if cmd_data:
            interpreter_commande(cmd_data, servo_epaule, servo_coude, servo_poignet)

# Point d’entrée
if __name__ == "__main__":
    main()
