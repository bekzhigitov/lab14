from django.shortcuts import render, get_object_or_404, redirect
from .models import Material, Subject
from .forms import MaterialForm, ReviewForm

from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required


def home(request):
    subjects = Subject.objects.all()
    recent_materials = Material.objects.order_by('-created_at')[:5]
    return render(request, 'library/home.html', {
        'subjects': subjects,
        'recent_materials': recent_materials
    })


def material_list(request):
    materials = Material.objects.all().order_by('-created_at')
    subjects = Subject.objects.all()

    subject_id = request.GET.get('subject')
    search = request.GET.get('search')

    if subject_id:
        materials = materials.filter(subject_id=subject_id)

    if search:
        materials = materials.filter(title__icontains=search)

    return render(request, 'library/material_list.html', {
        'materials': materials,
        'subjects': subjects
    })


def material_detail(request, pk):
    material = get_object_or_404(Material, pk=pk)
    reviews = material.reviews.all().order_by('-created_at')

    return render(request, 'library/material_detail.html', {
        'material': material,
        'reviews': reviews
    })


@login_required
def material_create(request):
    if request.method == 'POST':
        form = MaterialForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('material_list')
    else:
        form = MaterialForm()

    return render(request, 'library/material_form.html', {'form': form})


@login_required
def material_update(request, pk):
    material = get_object_or_404(Material, pk=pk)

    if request.method == 'POST':
        form = MaterialForm(request.POST, instance=material)
        if form.is_valid():
            form.save()
            return redirect('material_detail', pk=material.pk)
    else:
        form = MaterialForm(instance=material)

    return render(request, 'library/material_form.html', {'form': form})


@login_required
def material_delete(request, pk):
    material = get_object_or_404(Material, pk=pk)

    if request.method == 'POST':
        material.delete()
        return redirect('material_list')

    return render(request, 'library/confirm_delete.html', {'material': material})


@login_required
def add_review(request, pk):
    material = get_object_or_404(Material, pk=pk)

    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.material = material
            review.save()
            return redirect('material_detail', pk=material.pk)
    else:
        form = ReviewForm()

    return render(request, 'library/review_form.html', {
        'form': form,
        'material': material
    })


def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()

    return render(request, 'library/register.html', {'form': form})


def login_view(request):
    error = ''

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            error = 'Логин немесе құпиясөз қате'

    return render(request, 'library/login.html', {'error': error})


def logout_view(request):
    logout(request)
    return redirect('home')