from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView

from .models import Reserva


class ReservaListView(ListView):
    model = Reserva
    template_name = 'reservas/list.html'
    context_object_name = 'reservas'


class ReservaCreateView(CreateView):
    model = Reserva
    fields = '__all__'
    template_name = 'reservas/create.html'
    success_url = reverse_lazy('reservas:reserva_list')


class ReservaUpdateView(UpdateView):
    model = Reserva
    fields = '__all__'
    template_name = 'reservas/update.html'
    success_url = reverse_lazy('reservas:reserva_list')


class ReservaDeleteView(DeleteView):
    model = Reserva
    template_name = 'reservas/delete.html'
    success_url = reverse_lazy('reservas:reserva_list')