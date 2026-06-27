from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView

from .models import Perfil


class UsuarioListView(ListView):
    model = Perfil
    template_name = 'usuarios/list.html'
    context_object_name = 'usuarios'


class UsuarioCreateView(CreateView):
    model = Perfil
    fields = '__all__'
    template_name = 'usuarios/create.html'
    success_url = reverse_lazy('usuarios:usuario_list')


class UsuarioUpdateView(UpdateView):
    model = Perfil
    fields = '__all__'
    template_name = 'usuarios/update.html'
    success_url = reverse_lazy('usuarios:usuario_list')


class UsuarioDeleteView(DeleteView):
    model = Perfil
    template_name = 'usuarios/delete.html'
    success_url = reverse_lazy('usuarios:usuario_list')