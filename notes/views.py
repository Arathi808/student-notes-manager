from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import NoteForm
from .models import Note
from django.core.paginator import Paginator
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful!')
            return redirect('home')
    else:
        form = UserCreationForm()

    return render(request, 'registration/register.html', {'form': form})

def home(request):
    return render(request, 'notes/home.html')

@login_required
def add_note(request):

    if request.method == 'POST':
        form = NoteForm(request.POST)

        if form.is_valid():
            note = form.save(commit=False)
            note.owner = request.user
            note.save()

            messages.success(request, 'Note added successfully!')
            return redirect('notes_list')

    else:
        form = NoteForm()

    return render(request, 'notes/add_note.html', {'form': form})   

@login_required
def notes_list(request):
    notes = Note.objects.filter(owner=request.user).order_by('-created_at')

    search_query = request.GET.get('search')
    subject_filter = request.GET.get('subject')

    if search_query:
        notes = notes.filter(title__icontains=search_query)

    if subject_filter:
        notes = notes.filter(subject=subject_filter)

    paginator = Paginator(notes, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'notes/notes_list.html', {
        'notes': page_obj,
        'page_obj': page_obj,
        'search_query': search_query,
        'subject_filter': subject_filter,
        'subject_choices': Note.SUBJECT_CHOICES,
    })

@login_required
def note_detail(request, pk):
    note = get_object_or_404(Note, pk=pk, owner=request.user)

    return render(request, 'notes/note_detail.html', {'note': note})

@login_required
def edit_note(request, pk):
    note = get_object_or_404(Note, pk=pk, owner=request.user)
    print("NOTE ID:", note.pk)

    if request.method == 'POST':
        form = NoteForm(request.POST, instance=note)
        if form.is_valid():
            form.save()
            messages.success(request, 'Note updated successfully!')
            return redirect('notes_list')

    else:
        form = NoteForm(instance=note)

    return render(request, 'notes/edit_note.html', {'form': form})

@login_required
def delete_note(request, pk):
    note = get_object_or_404(Note, pk=pk, owner=request.user)

    if request.method == 'POST':
        note.delete()
        messages.success(request, 'Note deleted successfully!')
        return redirect('notes_list')

    return render(request, 'notes/delete_note.html', {'note': note})