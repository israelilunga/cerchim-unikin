from django.db import models
from django.contrib.auth.models import AbstractUser
import uuid
import os

def get_unique_matricule():
    return f'CER-{str(uuid.uuid4().int)[:3]}-{str(uuid.uuid4().int)[:3]}'

def user_directory_path(instance, filename):
    return f'profiles/user_{instance.matricule}/{filename}'

class User(AbstractUser):
    SEXE_CHOICES = [('M', 'Masculin'), ('F', 'Féminin')]
    PROMOTION_CHOICES = [
        ('L1','L1'),('L2','L2'),('L3','L3'),
        ('M1','M1'),('M2','M2'),
        ('D1','D1'),('D2','D2'),('D3','D3')
    ]
    
    TYPE_DIRIGEANT_CHOICES = [
        ('PRESIDENT', 'Président'),
        ('SECRETAIRE', 'Secrétaire'),
    ]

    postnom = models.CharField(max_length=150, blank=True)
    matricule = models.CharField(max_length=11, unique=True, default=get_unique_matricule, editable=False)
    date_naissance = models.DateField(null=True, blank=True)
    sexe = models.CharField(max_length=1, choices=SEXE_CHOICES, default='M')
    promotion = models.CharField(max_length=2, choices=PROMOTION_CHOICES, default='L1')
    
    is_dirigeant = models.BooleanField(default=False)
    type_dirigeant = models.CharField(max_length=20, choices=TYPE_DIRIGEANT_CHOICES, null=True, blank=True)
    
    photo = models.ImageField(upload_to=user_directory_path, null=True, blank=True)
    est_verifie = models.BooleanField(default=False)
    member_card = models.FileField(upload_to='cartes/', null=True, blank=True)

    USERNAME_FIELD = 'matricule' 
    REQUIRED_FIELDS = ['email', 'username']

    def __str__(self):
        return f"{self.matricule} - {self.type_dirigeant if self.is_dirigeant else 'Membre'}"