from django.contrib import messages
from django.shortcuts import redirect, render
from .forms import ContactForm
from .models import Profile, Project


def home(request):
    profile = Profile.objects.first()
    projects = Project.objects.all()
    return render(request, "home/index.html", {
        "profile": profile,
        "projects": projects,
        "contact_form": ContactForm(),
    })


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thanks! Your message has been sent.")
        else:
            messages.error(request, "Please check the form and try again.")
    return redirect("home")
