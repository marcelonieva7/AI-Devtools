from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Todo

class TodoList(ListView):
    model = Todo
    template_name = 'todos/todo_list.html'
    context_object_name = 'todos'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context

class TodoDetail(DetailView):
    model = Todo
    template_name = 'todos/todo_detail.html'
    context_object_name = 'todo'

class TodoCreate(CreateView):
    model = Todo
    template_name = 'todos/todo_form.html'
    fields = ['description', 'completed']
    success_url = reverse_lazy('todo_list')

    def form_valid(self, form):
        form.instance.title = form.instance.description.split('\n')[0]
        return super().form_valid(form)

class TodoUpdate(UpdateView):
    model = Todo
    template_name = 'todos/todo_form.html'
    fields = ['description', 'completed']
    success_url = reverse_lazy('todo_list')

    def form_valid(self, form):
        form.instance.title = form.instance.description.split('\n')[0]
        return super().form_valid(form)

class TodoDelete(DeleteView):
    model = Todo
    template_name = 'todos/todo_confirm_delete.html'
    context_object_name = 'todo'
    success_url = reverse_lazy('todo_list')
