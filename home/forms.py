from django import forms
from .models import Post

class PostCreateUpdateForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'body']

class PostSearchForm(forms.Form):
    search = forms.CharField(label='', required=False, widget=forms.TextInput(attrs={'class': 'form-control',
                                                                                     'type': 'search',
                                                                                     'placeholder': 'Search',
                                                                                     'name': 'search'}))
