from lib2to3.fixes.fix_input import context

from PIL.ImImagePlugin import number
from django.http import Http404
from django.shortcuts import render

from main.models import Car, Sale, Client


def cars_list_view(request):
    cars = Car.objects.all()
    context = {'cars': cars}
    template_name = 'main/list.html'
    return render(request, template_name, context)  # передайте необходимый контекст


def car_details_view(request, car_id):
    try:
        number = int(car_id)
        car = Car.objects.get(id = number)
        template_name = 'main/details.html'
        context = {'car': car}
        return render(request, template_name, context)
    except Car.DoesNotExist:
        raise Http404('Car not found')
    # передайте необходимый контекст
# получите авто, если же его нет, выбросьте ошибку 404

def sales_by_car(request, car_id):
    try:
        sales = Sale.objects.filter(car=car_id)
        car = Car.objects.get(id = car_id)
        context = {'car': car,
                   'sales': sales}
        template_name = 'main/sales.html'
        return render(request, template_name, context)
    except Sale.DoesNotExist:
        raise Http404('Car not found')
