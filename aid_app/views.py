from django.shortcuts import render


# Create your views here.
from django.views.generic import ListView, DetailView, CreateView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .models import AidRequest, Resource
from .forms import AidRequestForm, ResourceForm
from django.contrib.auth.decorators import login_required


# Generic ListView for displaying all aid requests
class AidRequestListView(ListView):
    model = AidRequest
    template_name = 'aid_app/request_list.html'
    context_object_name = 'requests'
    ordering = ['-created_at']
    paginate_by = 10

# Generic DetailView for individual aid request
class AidRequestDetailView(DetailView):
    model = AidRequest
    template_name = 'aid_app/request_detail.html'

# Generic CreateView for creating new aid requests
class AidRequestCreateView(LoginRequiredMixin, CreateView):
    model = AidRequest
    form_class = AidRequestForm
    template_name = 'aid_app/request_form.html'
    success_url = reverse_lazy('request-list')
    
    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

# Generic ListView for resources
class ResourceListView(ListView):
    model = Resource
    template_name = 'aid_app/resource_list.html'
    context_object_name = 'resources'

# Function-based view for dashboard (mixing styles)
from django.contrib.auth.decorators import login_required

@login_required(login_url='/accounts/login/')
def dashboard(request):
    user_requests = AidRequest.objects.filter(user=request.user)
    return render(request, 'aid_app/dashboard.html', {'user_requests': user_requests})
