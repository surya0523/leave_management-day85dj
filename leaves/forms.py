# leaves/forms.py
from django import forms
from .models import LeaveRequest

class LeaveRequestForm(forms.ModelForm):
    class Meta:
        model = LeaveRequest
        fields = ['reason']

class StaffLeaveUpdateForm(forms.ModelForm):
    class Meta:
        model = LeaveRequest
        fields = ['status']