from django.shortcuts import render, redirect, get_object_or_404
from django.template.defaultfilters import title
from django.views import View
from .models import Client

class ListView(View):
    def get(self, request):
        clients = Client.objects.all()
        return render(request, 'index.html', {'clients': clients})

class DetailViews(View):
    def get(self, request, pk):
        mijoz = get_object_or_404(Client, id=pk)
        mijoz = Client.objects.get(id=pk)
        return render(request, 'detail.html', {'mijoz': mijoz})

class CreateViews(View):
    def get(self, request):
        return render(request, 'create_client.html')
    def post(self, request):
        print(request.POST)
        title = request.POST.get('title')
        date = request.POST.get('date')
        filial = request.POST.get('filial')
        phone = request.POST.get('phone')
        email = request.POST.get('email')

        mijoz = Client.objects.create(
            title=title,
            date=date,
            filial=filial,
            phone=phone,
            email=email
        )
        mijoz.save()
        return redirect('index')


class UpdateViews(View):
    def get(self, request, pk):
        mijoz = Client.objects.filter(id=pk).first()
        return render(request, 'update_client.html', {'mijoz': mijoz})

    def post(self, request, pk):
        mijoz = Client.objects.filter(id=pk).first()

        mijoz.title = request.POST.get('title')
        mijoz.date = request.POST.get('date')
        mijoz.filial = request.POST.get('filial')
        mijoz.phone = request.POST.get('phone')
        mijoz.email = request.POST.get('email')

        mijoz.save()
        return redirect('index')


class DeleteViews(View):
    def get(self, request, pk):
        mijoz = Client.objects.filter(id=pk).first()
        mijoz.delete()
        return redirect('index')










































# def index(request):
#     data=Client.objects.all()
#     context = {
#         'mijozlar': data,
#     }
#     return render(request, 'index.html', context)
#
# def detail(request, client_id):
#     mijoz = Client.objects.get(id=client_id)
#     print(mijoz)
#     return render(request, 'detail.html', {'mijoz': mijoz})
#
#
# def create_client(request):
#     if request.method == 'POST':
#         title = request.POST['title']
#         date = request.POST['date']
#         filial = request.POST['filial']
#         phone = request.POST['phone']
#         email = request.POST['email']
#
#         mijoz = Client.objects.create(
#             title = title,
#             date = date,
#             filial = filial,
#             phone = phone,
#             email = email
#         )
#         mijoz.save()
#         return redirect('index')
#     return render(request, 'create_client.html')
#
#
# def update(request, id):
#     mijoz = Client.objects.get(id=id)
#
#     if request.method == 'POST':
#         mijoz.title = request.POST['title']
#         mijoz.date = request.POST['date']
#         mijoz.filial = request.POST['filial']
#         mijoz.phone = request.POST['phone']
#         mijoz.email = request.POST['email']
#         mijoz.save()
#         return redirect('index')
#     return render(request, 'update_client.html', {'mijoz': mijoz})
#
#
# def delete(request, id):
#     mijoz = Client.objects.get(id=id)
#     mijoz.delete()
#     return redirect('index')




