import re
from django import forms
from django.core.exceptions import ValidationError
from .models import Student

NAME_RE = re.compile(r'^[A-Za-z\s]+$')
DIGITS_RE = re.compile(r'^\d+$')


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = [
            'full_name',
            'university_id',
            'national_id',
            'mobile',
            'address',
            'date_of_birth',
            'image',
        ]
        labels = {
            'full_name': 'Full Name',
            'university_id': 'University ID',
            'national_id': 'ID Number',
            'mobile': 'Mobile Number',
            'address': 'Address',
            'date_of_birth': 'Date of Birth',
            'image': 'Image',
        }
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Ahmed Ali'}),
            'university_id': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '9 digits, starts with 1 or 2'}),
            'national_id': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '9 digits, starts with 9/8/4'}),
            'mobile': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '10 digits, starts with 059 or 056'}),
            'address': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Max 150 characters'}),
            'date_of_birth': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        }
        error_messages = {
            'university_id': {
                'unique': 'This University ID already exists. Please enter a different one.',
            }
        }

    def clean_full_name(self):
        name = (self.cleaned_data.get('full_name') or '').strip()
        if not NAME_RE.match(name):
            raise ValidationError('Name must contain letters and spaces only (no numbers or symbols).')
        return name

    def clean_university_id(self):
        uid = (self.cleaned_data.get('university_id') or '').strip()
        if not DIGITS_RE.match(uid):
            raise ValidationError('University ID must contain digits only.')
        if len(uid) != 9:
            raise ValidationError('University ID must be exactly 9 digits.')
        if uid[0] not in ('1', '2'):
            raise ValidationError('University ID must start with 1 or 2.')
        return uid

    def clean_national_id(self):
        nid = (self.cleaned_data.get('national_id') or '').strip()
        if not DIGITS_RE.match(nid):
            raise ValidationError('ID Number must contain digits only.')
        if len(nid) != 9:
            raise ValidationError('ID Number must be exactly 9 digits.')
        if nid[0] not in ('9', '8', '4'):
            raise ValidationError('ID Number must start with 9, 8, or 4 only.')
        return nid

    def clean_mobile(self):
        mobile = (self.cleaned_data.get('mobile') or '').strip()
        if not DIGITS_RE.match(mobile):
            raise ValidationError('Mobile Number must contain digits only.')
        if len(mobile) != 10:
            raise ValidationError('Mobile Number must be exactly 10 digits.')
        if not (mobile.startswith('059') or mobile.startswith('056')):
            raise ValidationError('Mobile Number must start with 059 or 056.')
        return mobile

    def clean_address(self):
        addr = (self.cleaned_data.get('address') or '').strip()
        if len(addr) > 150:
            raise ValidationError('Address must not exceed 150 characters.')
        return addr

    def clean_image(self):
        img = self.cleaned_data.get('image')
        if not img:
            return img
        name = (img.name or '').lower()
        if not (name.endswith('.jpg') or name.endswith('.jpeg') or name.endswith('.png')):
            raise ValidationError('Image must be JPG or PNG only.')
        return img
