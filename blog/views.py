# blog/views.py 

from django.views.generic import ListView, DetailView 
from .models import Post 
from django.views.generic.edit import CreateView, UpdateView, DeleteView 
from django.urls import reverse_lazy 
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin 

class BlogListView(LoginRequiredMixin, ListView):
    model = Post
    template_name = "home.html"
    context_object_name = 'posts'

class BlogDetailView(LoginRequiredMixin, DetailView):
    model = Post
    template_name = "post_detail.html"

class BlogCreateView(LoginRequiredMixin, CreateView): 
    model = Post 
    template_name = "post_new.html" 
    fields = ["title", "body"] 
    def form_valid(self, form): 
        form.instance.author = self.request.user 
        return super().form_valid(form) 

class BlogUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView): 
    model = Post 
    template_name = "post_edit.html" 
    fields = ["title", "body"] 
    def test_func(self): 
        obj = self.get_object() 
        return obj.author == self.request.user 
    
class BlogDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView): 
    model = Post 
    template_name = "post_delete.html" 
    success_url = reverse_lazy("home") 
    def test_func(self): 
        obj = self.get_object() 
        return obj.author == self.request.user

def form_valid(self, form):
    print("DEBUG user autenticado:", self.request.user)
    print("DEBUG autenticado:", self.request.user.is_authenticated)
    form.instance.author = self.request.user
    return super().form_valid(form)