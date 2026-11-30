from django.shortcuts import render
from .forms import FormContatto
from django.http import HttpResponse

# Create your views here.
def contatti(request):

    # Se la richiesta è di tipo POST possiamo processare i dati
    if request.method == "POST":
        # Creiamo l'istaanza del form la popoliamo con i dati della POST request (binding)
        form = FormContatto(request.POST)

        # is_valid() controlla se il form è valido
        if form.is_valid():
            # ora possiamo usare i dati validati
            # cleaned_data("nome_dato") ci permette di accedere ai dati validati e convertiti in tipi standard di python
            print("Il Form è valido.")
            print("Salvo nel database.")
            nuovo_contatto = form.save()
            """print("NOME: ", form.cleaned_data["nome"])
            print("COGNOME: ", form.cleaned_data["cognome"])
            print("EMAIL: ", form.cleaned_data["email"])
            print("CONTENUTO: ", form.cleaned_data["contenuto"])"""
            print("new_post: ", nuovo_contatto)
            print(nuovo_contatto.nome)
            print(nuovo_contatto.cognome)
            print(nuovo_contatto.email)
            print(nuovo_contatto.contenuto)

            # messaggio di ringraziamento per averci contattato
            return HttpResponse("<h1>Grazie per averci contattato.</h1>")

    # Se la richiesta HTTP usa il metodo GET o altri metodi, creo il form vuoto
    else:
        form = FormContatto()

    # arriviamo a questo punto se è la prima richiesta o se il form non è valido
    context = {"form": form}
    return render(request, "contatto.html", context)