from django.shortcuts import render
from .models import task
from django.views.generic import ListView,TemplateView,CreateView,UpdateView,DeleteView,FormView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from .forms import taskform
from .forms import SignUpForm
from django.contrib.auth import login
from django.shortcuts import redirect


class tasklistview(LoginRequiredMixin,ListView):
    model=task
    template_name='task_list.html'
    context_object_name='tasks'
    def queryset(self):
        return task.objects.filter(user=self.request.user)
    
class Homeview(TemplateView):
        template_name='home.html'

class Aboutview(TemplateView):
        template_name='about.html'

class contactview(TemplateView):
      template_name='contact.html'

class TaskCreateView(LoginRequiredMixin,CreateView):
      model=task
      form_class=taskform
      template_name='task_form.html'
      success_url=reverse_lazy('task_list')
      def form_valid(self,form):
            form.instance.user=self.request.user
            return super().form_valid(form)

class TaskUpdateView(LoginRequiredMixin, UpdateView):
    model =task
    form_class = taskform
    template_name = "task_form.html"
    success_url = reverse_lazy("task_list")

    def get_queryset(self):
        return task.objects.filter(user=self.request.user)
    
class TaskDeleteView(LoginRequiredMixin, DeleteView):
    model = task
    template_name = "task_confirm_delete.html"
    success_url = reverse_lazy("task_list")

    def get_queryset(self):
        return task.objects.filter(user=self.request.user)
    
class UserLoginView(LoginView):
    template_name = "login.html"

class UserLogoutView(LogoutView):
    next_page = "login"  

class SignUpView(FormView):
    template_name = "signup.html"
    form_class = SignUpForm
    success_url = reverse_lazy("task_list")

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        return redirect("task_list")
        
    

                 
# Create your views here.