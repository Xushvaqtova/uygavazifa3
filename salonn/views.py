from django.shortcuts import render, redirect
from django.template.defaultfilters import title

from .models import Client

def index(request):
    data=Client.objects.all()
    context = {
        'mijozlar': data,
    }
    return render(request, 'index.html', context)

def detail(request, client_id):
    mijoz = Client.objects.get(id=client_id)
    print(mijoz)
    return render(request, 'detail.html', {'mijoz': mijoz})


def create_client(request):
    if request.method == 'POST':
        title = request.POST['title']
        date = request.POST['date']
        filial = request.POST['filial']
        phone = request.POST['phone']
        email = request.POST['email']

        mijoz = Client.objects.create(
            title = title,
            date = date,
            filial = filial,
            phone = phone,
            email = email
        )
        mijoz.save()
        return redirect('index')
    return render(request, 'create_client.html')


def update(request, id):
    mijoz = Client.objects.get(id=id)

    if request.method == 'POST':
        mijoz.title = request.POST['title']
        mijoz.date = request.POST['date']
        mijoz.filial = request.POST['filial']
        mijoz.phone = request.POST['phone']
        mijoz.email = request.POST['email']
        mijoz.save()
        return redirect('index')
    return render(request, 'update_client.html', {'mijoz': mijoz})


def delete(request, id):
    mijoz = Client.objects.get(id=id)
    mijoz.delete()
    return redirect('index')




