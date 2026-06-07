from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def home(request):
    return render(request, 'blog/home.html', {'title': 'Home'})

def about(request):
    return HttpResponse("<h1>About Page</h1>")


from .forms import ContactForm

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            # Process data...
            return render(request, 'blog/success.html')
    else:
        form = ContactForm()
    
    return render(request, 'blog/contact.html', {'form': form})