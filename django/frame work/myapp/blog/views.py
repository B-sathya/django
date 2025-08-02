from django.shortcuts import render, redirect, get_object_or_404
from .models import Post, AboutUs, ContactMessage
from .forms import ContactForm

def index(request):
    posts = Post.objects.all()
    return render(request, "blog/index.html", {"posts": posts})

def detail(request, slug):
    post = get_object_or_404(Post, slug=slug)
    return render(request, "blog/detail.html", {"post": post})

def new_url_view(request):
    return render(request, "blog/new_page.html")

def old_url_redirect(request):
    return redirect('blog:new_page_url')

def contact_view(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('blog:contact')
    else:
        form = ContactForm()
    return render(request, "blog/contact.html", {"form": form})

def about_view(request):
    about = AboutUs.objects.first()
    return render(request, "blog/about.html", {"about": about})

def show_message(request):
    messages = ContactMessage.objects.all()
    return render(request, "blog/message.html", {"messages": messages})

def edit_msg(request, msg_id):
    msg = get_object_or_404(ContactMessage, id=msg_id)
    if request.method == "POST":
        form = ContactForm(request.POST, instance=msg)
        if form.is_valid():
            form.save()
            return redirect('blog:messages')
    else:
        form = ContactForm(instance=msg)
    return render(request, "blog/edit_msg.html", {"form": form})

def delete_message(request, pk):
    message = get_object_or_404(ContactMessage, pk=pk)
    message.delete()
    return redirect('blog:messages')