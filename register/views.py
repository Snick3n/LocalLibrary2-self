from django.shortcuts import render, redirect
from .forms import RegisterForm
from django.contrib.auth.models import User, Group
from django.core.exceptions import ObjectDoesNotExist

def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            uname = form.cleaned_data['username']
            form.save()  # actually creates the user

            # Best-effort: add to LibraryMember if it exists, but don't break if not
            try:
                user = User.objects.get(username=uname)
                lib_group = Group.objects.get(name='LibraryMember')
                user.groups.add(lib_group)
                user.save()
            except (ObjectDoesNotExist, User.DoesNotExist):
                pass

            return redirect('login')
        return render(request, "register.html", {"form": form})
    else:
        form = RegisterForm()
    return render(request, "register.html", {"form": form})
