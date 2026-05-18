from django.shortcuts import render, redirect
from .models import Book, Author
from django.views.generic import UpdateView, DeleteView
from django.urls import reverse_lazy
from .forms import RegisterForm
from django.contrib.auth.models import Group
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash
from django.http import HttpResponseForbidden
from django.utils import timezone
from django.contrib.auth import authenticate, login, logout
from .models import UserSession

def register(request):

    if request.method == 'POST':

        form = RegisterForm(request.POST)

        if form.is_valid():

            user = form.save()

            group = Group.objects.get(name='OrdinaryUser')

            user.groups.add(group)

            return redirect('login')

    else:
        form = RegisterForm()

    return render(request, 'books/register.html', {'form': form})

def user_login(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            UserSession.objects.create(
                user=user,
                login_time=timezone.now()
            )

            return redirect('book_list')

    return render(request, 'books/login.html')

def user_logout(request):
    if request.user.is_authenticated:
        session = UserSession.objects.filter(
            user=request.user,
            logout_time__isnull=True
        ).last()

        if session:

            session.logout_time = timezone.now()

            session.duration = (
                session.logout_time - session.login_time
            )

            session.save()
    logout(request)

    return redirect('login')

def book_list(request):

    books = Book.objects.all()

    return render(request, 'books/list.html', {'books': books})


def add_book(request):

    if not request.user.groups.filter(name='Manager').exists():
        return HttpResponseForbidden("You are not allowed!")

    if request.method == 'POST':

        title = request.POST.get('title')
        year = request.POST.get('year')
        author_id = request.POST.get('author')

        author = Author.objects.get(id=author_id)

        Book.objects.create(
            title=title,
            year=year,
            author=author
        )

        return redirect('book_list')

    authors = Author.objects.all()

    return render(request, 'books/add.html', {'authors': authors})


@login_required
def change_password(request):

    if request.method == 'POST':

        form = PasswordChangeForm(request.user, request.POST)

        if form.is_valid():

            user = form.save()

            update_session_auth_hash(request, user)

            return redirect('book_list')

    else:

        form = PasswordChangeForm(request.user)

    return render(
        request,
        'books/password_change.html',
        {'form': form}
    )


class BookUpdateView(UpdateView):

    model = Book
    fields = ['title', 'year', 'author']
    template_name = 'books/edit.html'
    success_url = reverse_lazy('book_list')

    def dispatch(self, request, *args, **kwargs):

        if not request.user.groups.filter(name='Manager').exists():
            return HttpResponseForbidden("You are not allowed!")

        return super().dispatch(request, *args, **kwargs)


class BookDeleteView(DeleteView):

    model = Book
    template_name = 'books/delete.html'
    success_url = reverse_lazy('book_list')

    def dispatch(self, request, *args, **kwargs):

        if not request.user.groups.filter(name='Manager').exists():
            return HttpResponseForbidden("You are not allowed!")

        return super().dispatch(request, *args, **kwargs)