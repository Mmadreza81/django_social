from django import forms
from .models import Comments

class CommentCreateForm(forms.ModelForm):
    class Meta:
        model = Comments
        fields = ['body']
        widgets = {
            'body': forms.Textarea(attrs={'class': 'form-control', 'row': 5})
        }

class CommentReplyForm(forms.ModelForm):
    class Meta:
        model = Comments
        fields = ['body']
        widgets = {
            'body': forms.Textarea(attrs={'class': 'form-control', 'row': 5})
        }
