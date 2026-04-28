from django import forms
from .models import Post

class PostForm(forms.ModelForm):
  class Meta: #Without Meta, Django has no idea what model to build the form from.
        model = Post
        fields = ('title', 'text')