from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView

from .models import Libro


class LibroListView(ListView):
    model = Libro
    template_name = 'libros/list.html'
    context_object_name = 'libros'


class LibroCreateView(CreateView):
    model = Libro
    fields = '__all__'
    template_name = 'libros/create.html'
    success_url = reverse_lazy('libros:libro_list')


class LibroUpdateView(UpdateView):
    model = Libro
    fields = '__all__'
    template_name = 'libros/update.html'
    success_url = reverse_lazy('libros:libro_list')


class LibroDeleteView(DeleteView):
    model = Libro
    template_name = 'libros/delete.html'
    success_url = reverse_lazy('libros:libro_list')