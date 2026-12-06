from django.contrib import admin
from .models import Note
# Register your models here.
@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    
    list_display = ('title', 'owner', 'subject', 'is_important', 'created_at',  'updated_at')
    search_fields = ('title', 'content')
    list_filter = ('subject', 'is_important')