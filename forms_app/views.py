from django.shortcuts import render
from .forms import FormContatto
from django.http import HttpResponse
from .models import Contatto
from django.shortcuts import get_object_or_404,redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import login_required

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
    context={"form": form}
    return render(request, "contatto.html", context)

def lista_contatti(request):
    contatti = Contatto.objects.all()
    context={'contatti' : contatti}
    return render(request, "lista_contatti.html", context)

@login_required(login_url="/accounts/login")
def modifica_contatto(request, pk):
    #preleva dal db l'oggetto corrispondente alla chiave
    contatto = get_object_or_404(Contatto, id=pk)

    if request.method == "GET": # prima get per caricare il form
        form = FormContatto(instance=contatto) # al costruttore del form passo il contatto del db
    if request.method == "POST": # seconda chiamata per modificare il contatto
        form = FormContatto(request.POST, instance=contatto) # ora passo oltre al contatto prelevato dal db anche i dati modificati
        if form.is_valid():
            form.save()
            return redirect('forms_app:lista_contatti') # url che reinderizza alla pagina lista_contatti.html
    context={'form' : form, 'contatto' : contatto}
    return render(request, 'modifica_contatto.html', context)

@staff_member_required(login_url="/account/login")
def elimina_contatto(request, pk):
    contatto = get_object_or_404(Contatto, id=pk)
    if request.method == "POST": # l'utente ha inviato il form di conferma eliminazione
        contatto.delete() 
        return redirect('forms_app:lista_contatti')
    context={'contatto':contatto}
    return render(request, 'elimina_contatto.html', context)