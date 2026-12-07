from django.shortcuts import render, get_object_or_404
from django.http import HttpResponseRedirect
from django.views.decorators.http import require_POST
from django.urls import reverse
from .forms import UrlForm
from .models import Url
from django.contrib.auth.decorators import login_required

@login_required
def home(request):
    context = {'urls':Url.objects.filter(owner=request.user)}
    return render(request, 'shortner/home.html', context)

@login_required
def create_url(request):
    if request.method != 'POST':
        form = UrlForm()
    else:
        form = UrlForm(data=request.POST)
        if form.is_valid():
            new_url = form.save(commit=False)
            new_url.owner = request.user
            new_url.save()
            return HttpResponseRedirect(reverse('home'))

    context = {'form':form}
    return render(request, 'shortner/create_url.html', context)

@login_required
def edit_url(request, shortned_url):
    # só o dono do link pode editar; link inexistente ou de outra pessoa -> 404
    url = get_object_or_404(Url, shortned_url=shortned_url, owner=request.user)
    if request.method != 'POST':
        form = UrlForm(instance=url)
    else:
        form = UrlForm(instance=url, data=request.POST)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect(reverse('home'))

    context = {'url': url, 'form': form}
    return render(request, 'shortner/edit_url.html', context)

@login_required
@require_POST  # excluir muda dados: nunca por GET (link/imagem de terceiros poderia disparar)
def delete_url(request, shortned_url):
    # só o dono do link pode excluir; link inexistente ou de outra pessoa -> 404
    url = get_object_or_404(Url, shortned_url=shortned_url, owner=request.user)
    url.delete()
    return HttpResponseRedirect(reverse('home'))

def acess_url(request, shortned_url):
    # público: qualquer pessoa pode acessar o link curto; inexistente -> 404
    url = get_object_or_404(Url, shortned_url=shortned_url)
    destination = url.original_url.strip()
    if not destination.startswith(('http://', 'https://')):
        destination = f'https://{destination}'
    return HttpResponseRedirect(destination)
