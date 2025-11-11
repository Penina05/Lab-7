
# Soumettez ce fichier via brightspace
# Vous ne devriez pas modifier la signature (nom, entrée, type de retour) de cette fonction.

def traduit(angle: float) -> int:
	"""
	Convertit un angle en degrés vers l'entrée correspondante
	pour la méthode duty_u16 de la classe servo.
	"""
	"""
	Voir https://docs.micropython.org/en/latest/library/machine.PWM.html pour plus
	de détails sur la méthode duty_u16
	"""

	# Vérifie que l'angle est dans la plage 0–180
	if angle < 0:
		angle = 0
	elif angle > 180:
		angle = 180

	# Étape 1 : calcul de la largeur d'impulsion (en microsecondes)
	pulse_width = 500 + (2500 - 500) * (angle / 180)

	# Étape 2 : calcul du rapport cyclique
	duty_cycle = pulse_width / 20000  # 20 ms = 20000 µs

	# Étape 3 : conversion en valeur entre 0 et 65535
	duty_value = int(duty_cycle * 65535)

	return duty_value
