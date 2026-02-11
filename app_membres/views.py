from django.shortcuts import render,redirect
# from django.contrib import messages
from .models import Membres
import re
import hashlib
import os
# from django.shortcuts import redirect
from django.contrib.auth import logout

def mdp_crypter(mdp):
    mdp_hasher = hashlib.sha384()
    mdp_hasher.update(mdp.encode("utf-8"))
    
    return mdp_hasher.hexdigest()


def Entrer_image(request,image):
    if "image" in request.FILES:
        fichiers = request.FILES["image"]
        path = os.path.splitext(fichiers.name) 
    
    new_name = f"{image}{path[1]}"
    emplacement = os.path.join("static/images/membres/",new_name)
    
    with open(emplacement,"wb") as dest:
        for donner in fichiers.chunks():
            dest.write(donner)
    return new_name   
    
    
    
def aff_inscription(request):
    return render(request, 'inscriptions.html')

def aff_connexion(request):
    return render(request, 'connexion.html')

def inscrire_membre(request):
    if request.method == 'POST' :
        nom = request.POST.get('nom')
        date_naissance = request.POST.get('date_naissance')
        email = request.POST.get('email')
        sexe = request.POST.get('sexe')
        mdp1 = request.POST.get('mdp1')
        mdp2 = request.POST.get('mdp2')
        nationalite = request.POST.get('nationalite')
        # image = request.FILES.get('image')

        if nom and email and date_naissance !="" and sexe!="" and nationalite :
  
            email_exist = Membres.objects.filter(email = email)
            
            nbr_email = len(email_exist)
            
            if nbr_email == 0:
                if mdp1 == mdp2:
                    if len(mdp1) < 8 :
                        return render(request,"inscriptions.html",
                        {"error":"le mot de passe doit contenir au moins 8 caracteres"})
                    elif not re.search(r'[a-zA-Z]',mdp1) or not re.search(r'[0-9]',mdp1):
                        return render(request,"inscriptions.html",{"error":"le mot de passe doit contenir à la fois des lettres et des chiffres"})
                    else:
                        insertion = Membres(
                            nom = nom,
                            date_naissance = date_naissance,
                            email = email,
                            sexe = sexe,
                            password = mdp_crypter(mdp1),
                            nationalite = nationalite,
                            images = f"static/images/membres/{Entrer_image(request,nom)}"
                        )
                        insertion.save()
                    return render(request,"connexion.html")
                else:
                    message = "Mots de passe non identique"
                    return render(request,"inscriptions.html",{"error":message})
            else:
                    message = "email existe déja"
                    return render(request,"inscriptions.html",{"error":message})
        else:
            message = "veuillez remplir les champs vide"
            return render(request,"inscriptions.html",{"error":message})
        
    return render(request,"inscriptions.html")

def connection_membre(request):
    if request.method == 'POST':
        email =  request.POST.get("email")
        password =  request.POST.get("password")
        
        
        validation = True 
        
        if email and password :
            try:
                email_exist = Membres.objects.get(email = email)
                if mdp_crypter(password) == email_exist.password:
                    validation = True 
                    email_donner ={
                        "id" : email_exist.id,
                        "email":email_exist.email,
                        "sexe" : email_exist.sexe,
                        "images":str(email_exist.images),
                        "date_naissance":str(email_exist.date_naissance),
                        "nationalite" : email_exist.nationalite
                      
                    }
                    if validation:
                        # le anarana mety foana eto zao oe client
                        request.session["client"] = email_donner
                        data = email_donner
                        # return render(request,"index.html",{"donner":data})
                        return redirect("http://127.0.0.1:8000/",{"donner":data})
                else:
                    validation = False
                    erreur = "Erreur adresse email ou mot de passe "   
                    return render(request,"connexion.html",{"erreur":erreur})
                 
                 
            except Membres.DoesNotExist:
                validation = False
                erreur = "Veuillez-vous inscrire"
                return render(request,"connexion.html",{"erreur":erreur})
        else:
            erreur = "Veuillez remplir tout les champs"
            return render(request,"connexion.html",{"erreur":erreur})
    return render(request,"connexion.html")

def deconnexion(request):
    # if 'client' in request.session:
    #     del request.session['client']  
    logout(request)
    return redirect('http://127.0.0.1:8000/')