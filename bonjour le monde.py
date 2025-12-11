from datetime import datetime

class Utilisateur:
	def __init__(self, id, nom, prenom, email, motDePasse):

		self.id = id
		self.nom = nom
		self.prenom = prenom
		self.email = email
		self.motDePasse = motDePasse
		self.historiqueRecherches = []
		self.dateInscription = datetime.now()

	def seConnecter(self):
		print(f"{self.nom} est connecter.")

	def seDeconnecter(self):
		print(f"{self.nom} est deconnecter.")

	def mettreAjourProfil(self, nom = None, prenom = None, email = None):
		if nom:
			self.nom = nom
		if prenom:
			self.prenom = prenom
		if email:
			self.email = email
		print("Profil mis a jour")

	def rechercherVideo(self,  motCle):
		print(f"{self.nom} recherche : {motCle}")
		self .historiqueRecherches.append(motCle)

	def voirHistorique(self):
		print("Historique des recherches : ")
		for recherche in self.historiqueRecherches :
			print("-", recherche)
