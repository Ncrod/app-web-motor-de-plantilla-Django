from django.shortcuts import render
def index(request):
    clientes = ['Kevin Usuga', 'Jhei Trujillo', 'Monica Montañez', 'Yaima Osorio', 'Rodrigo García']
    return render(request, 'index.html', {'nombre': 'Nicolás Rodríguez', 'clientes': clientes})

