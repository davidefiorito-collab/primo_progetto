from django.shortcuts import render,redirect
from .forms import SignUpForm

# Create your views here.

def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)  # Crea l'istanza con i dati inviati dall'utente
        if form.is_valid():  # Effettua la validazione
            form.save()
            return redirect('login')  # da personalizzare
    else:  # Richiesta GET: mostra il form vuoto
        form = SignUpForm()

    return render(request, 'registration/signup.html', {'form': form})