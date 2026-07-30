from django.shortcuts import render, get_object_or_404
from .models import Post, Category
from django.contrib import messages
from .models import Post, Category, ContactMessage

def post_list(request):
    posts = Post.objects.all()
    categories = Category.objects.all()
    recent_posts = Post.objects.all()[:3]
    return render(request, 'blog/post_list.html', {
        'posts': posts,
        'categories': categories,
        'recent_posts': recent_posts,
    })


def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    categories = Category.objects.all()
    recent_posts = Post.objects.all()[:3]
    return render(request, 'blog/post_detail.html', {
        'post': post,
        'categories': categories,
        'recent_posts': recent_posts,
    })

def about(request):
    categories = Category.objects.all()
    recent_posts = Post.objects.all()[:3]
    return render(request, 'blog/about.html', {
        'categories': categories,
        'recent_posts': recent_posts,
    })





def contact(request):
    if request.method == 'POST':
        ContactMessage.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            subject=request.POST.get('subject'),
            message=request.POST.get('message'),
        )
        messages.success(request, 'Your message has been sent successfully!')

    categories = Category.objects.all()
    recent_posts = Post.objects.all()[:3]
    return render(request, 'blog/contact.html', {
        'categories': categories,
        'recent_posts': recent_posts,
    })

def blog_list(request):
    posts = Post.objects.all()
    categories = Category.objects.all()
    recent_posts = Post.objects.all()[:3]
    return render(request, 'blog/blog_list.html', {
        'posts': posts,
        'categories': categories,
        'recent_posts': recent_posts,
    })