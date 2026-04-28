from django.shortcuts import render, get_object_or_404
from .models import Post
from django.utils import timezone
from .forms import PostForm

# Create your views here.
def post_list(request):
  posts = Post.objects.all()
  print("DEBUG POSTS:", posts)  
  return render(request, 'blog/post_list.html', {'posts': posts})

def post_detail(request, pk):
  post = get_object_or_404(Post, pk=pk)
  return render(request, 'blog/post_detail.html', {'post': post})

# def post_new(request):
#   print("POST NEW VIEW HIT")
#   form = PostForm()
#   return render(request, 'blog/post_edit.html', {'form':form})

def post_new(request):
    form = PostForm()

    print("FORM TYPE:", type(form))
    print("FORM FIELDS:", form.fields)

    return render(request, 'blog/post_edit.html', {'form': form})