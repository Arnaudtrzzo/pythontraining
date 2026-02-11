from django.db import models
import re
from django.core.exceptions import ValidationError
def valider_email(email):
    email_regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
#le petit 'r'manao oe expression reguliere 
    if not re.match(email_regex,email):
        raise ValidationError("Format email invalidé")

class Membres(models.Model):
    nom = models.CharField(max_length=200)
    date_naissance = models.DateField()
    email = models.EmailField(validators=[valider_email])
    sexe = models.TextField()
    password =  models.TextField()
    nationalite = models.TextField()
    images = models.ImageField(upload_to="membres/")
    