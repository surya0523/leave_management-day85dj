# leaves/views.py
from django.shortcuts import render, redirect
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib import messages
from django.urls import reverse_lazy

from .models import LeaveRequest
from .forms import LeaveRequestForm, StaffLeaveUpdateForm
from django.contrib.auth.forms import UserCreationForm

# --- Employee Views ---

class EmployeeLeaveListView(LoginRequiredMixin, ListView):
    model = LeaveRequest
    template_name = 'leaves/employee_leave_list.html'
    context_object_name = 'leave_requests'

    def get_queryset(self):
        return LeaveRequest.objects.filter(employee=self.request.user).order_by('-created_at')

class EmployeeLeaveCreateView(LoginRequiredMixin, CreateView):
    model = LeaveRequest
    form_class = LeaveRequestForm
    template_name = 'leaves/leave_form.html'
    success_url = reverse_lazy('employee_leave_list')

    def form_valid(self, form):
        form.instance.employee = self.request.user
        return super().form_valid(form)

class EmployeeLeaveUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = LeaveRequest
    form_class = LeaveRequestForm
    template_name = 'leaves/leave_form.html'
    success_url = reverse_lazy('employee_leave_list')

    def test_func(self):
        leave_request = self.get_object()
        return self.request.user == leave_request.employee and leave_request.status == 'Pending'

class EmployeeLeaveDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = LeaveRequest
    template_name = 'leaves/leave_confirm_delete.html'
    success_url = reverse_lazy('employee_leave_list')

    def test_func(self):
        leave_request = self.get_object()
        return self.request.user == leave_request.employee and leave_request.status == 'Pending'

# --- Staff Views ---

class StaffLeaveListView(LoginRequiredMixin, UserPassesTestMixin, ListView):
    model = LeaveRequest
    template_name = 'leaves/staff_leave_list.html'
    context_object_name = 'leave_requests'

    def test_func(self):
        return self.request.user.is_staff

class StaffLeaveUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = LeaveRequest
    form_class = StaffLeaveUpdateForm
    template_name = 'leaves/staff_update_form.html'  # New template for staff
    success_url = reverse_lazy('staff_leave_list')

    def test_func(self):
        return self.request.user.is_staff

# --- Superuser View ---

class SuperuserLeaveDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = LeaveRequest
    template_name = 'leaves/leave_confirm_delete.html'
    success_url = reverse_lazy('staff_leave_list')

    def test_func(self):
        return self.request.user.is_superuser



def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'கணக்கு உருவாக்கப்பட்டது! நீங்கள் இப்போது உள்நுழையலாம்.')
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'leaves/register.html', {'form': form})        