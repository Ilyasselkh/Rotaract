from .models import Membre, Evenement
from django.shortcuts import render, redirect
from .models import CandidatureMembre
from django.http import HttpResponse
from django.core.mail import send_mail
from django.http import JsonResponse
from django.contrib import messages

def accueil(request):
    evenements = Evenement.objects.all()
    return render(request, 'accueil.html', {'evenements': evenements})

def membres(request):
    membres = Membre.objects.all()
    return render(request, 'membres.html', {'membres': membres})

def detail_membre(request, membre_id):
    membre = Membre.objects.get(id=membre_id)
    return render(request, 'detail_membre.html', {'membre': membre})

def detail_evenement(request, evenement_id):
    evenement = Evenement.objects.get(id=evenement_id)
    return render(request, 'detail_evenement.html', {'evenement': evenement})





def devenir_membre(request):
    if request.method == 'POST':
        nom = request.POST.get('nom')
        prenom = request.POST.get('prenom')
        email = request.POST.get('email')
        telephone = request.POST.get('telephone')
        code_postal = request.POST.get('code_postal')
        message = request.POST.get('message', '')

        # Envoi de l'email
        subject = 'Nouvelle demande d\'adhésion'
        body = f"""
        Nom : {nom}
        Prénom : {prenom}
        Email : {email}
        Téléphone : {telephone}
        Code Postal : {code_postal}
        Message : {message}
        """
        send_mail(
            subject,
            body,
            'ilyaskhyari1@gmail.com',
            ['ilyaskhyari1@gmail.com'],
            fail_silently=False,
        )

        # Affiche un message de succès et vide le formulaire
        messages.success(request, "Votre demande a été envoyée avec succès !")
        #return redirect('devenir_membre')
        return JsonResponse({'success': True})

    return render(request, 'devenir_membre.html')


def success_view(request):
    return HttpResponse('Merci pour votre demande ! Nous vous contacterons bientôt.')

def success_view(request):
    return render(request, 'success.html')

def equipe(request):
    membres = Membre.objects.all()  # Récupère tous les membres
    return render(request, 'equipe.html', {'membres': membres})

def presentation(request):
    return render(request, 'presentation.html')


def liste_evenements(request):
    evenements = Evenement.objects.all()
    return render(request, 'evenements.html', {'evenements': evenements})

def evenements(request):
    return render(request, 'evenements.html')

def NosClubs(request):
    return render(request, 'NosClubs.html')
