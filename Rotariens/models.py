from django.db import models

class Membre(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    role = models.CharField(max_length=50)
    email = models.EmailField()
    telephone = models.CharField(max_length=15)
    image = models.ImageField(upload_to='membres_images/', blank=True, null=True)

    def _str_(self):
        return f"{self.prenom} {self.nom}"

class Evenement(models.Model):
    titre = models.CharField(max_length=200)
    date = models.DateTimeField()
    description = models.TextField()
    image = models.ImageField(upload_to='evenements_images/', blank=True, null=True)

    def _str_(self):
        return self.titre
    
class CandidatureMembre(models.Model):
    nom = models.CharField(max_length=100)
    email = models.EmailField()
    telephone = models.CharField(max_length=15)
    message = models.TextField()

    def __str__(self):
        return f"Candidature de {self.nom}"

class Evenement(models.Model):
    titre = models.CharField(max_length=200)
    description = models.TextField()
    date = models.DateField()
    image = models.ImageField(upload_to='evenements/', blank=True, null=True)

    def __str__(self):
        return self.titre
    

