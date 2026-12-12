from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import NoteForm
from .models import Note
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('/')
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
            return redirect('home')

    else:
        form = NoteForm()

    return render(request, 'notes/add_note.html', {'form': form})   

@login_required
def notes_list(request):
    notes = Note.objects.filter(owner=request.user).order_by('-created_at')

    return render(request, 'notes/notes_list.html', {'notes': notes})

@login_required
def note_detail(request, pk):
    note = get_object_or_404(Note, pk=pk, owner=request.user)

    return render(request, 'notes/note_detail.html', {'note': note})

@login_required
def edit_note(request, pk):
    note = get_object_or_404(Note, pk=pk, owner=request.user)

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