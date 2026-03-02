#gallery
#django imports
from django.contrib import messages
from django.shortcuts import render, redirect
from django.shortcuts import get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.http import FileResponse, Http404
from django.db.models import Q
from django.utils.dateparse import parse_date

#models and forms
from .models import *
from .forms import MemoryForm

#system imports
import os



#views
@login_required
def gallery_view(request):
    if request.method == 'POST':
        form = MemoryForm(request.POST, request.FILES)
        if form.is_valid():
            memory = form.save(commit=False)
            memory.owner = request.user
            memory.save()
            messages.success(request, "Memory uploaded successfully!")
            return redirect('gallery')
        else:
            # Show all form errors as messages
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    else:
        form = MemoryForm()

    # Show owner memories + all public memories from other users
    memories = Memory.objects.filter(models.Q(owner=request.user) | models.Q(is_public=True)).order_by('-created_at')
    return render(request, 'gallery/gallery.html', {'form': form, 'memories': memories})

@login_required
def download_memory(request, memory_id):
    try:
        memory = Memory.objects.get(id=memory_id)
        return FileResponse(
            open(memory.image.path, 'rb'),
            as_attachment=True,
            filename=os.path.basename(memory.image.path)
        )
    except Memory.DoesNotExist:
        messages.error(request, "Memory not found.")
        return redirect('gallery')
    except Exception as e:
        messages.error(request, f"Error downloading file: {str(e)}")
        return redirect('gallery')
    




@login_required
@require_POST
def toggle_public(request, memory_id):
    memory = get_object_or_404(Memory, id=memory_id, owner=request.user)
    memory.is_public = not memory.is_public
    memory.save()
    status = "Public" if memory.is_public else "Private"
    messages.success(request, f"Memory visibility changed to {status}.")
    return redirect('gallery')

@login_required
def delete_memory(request, memory_id):
    memory = get_object_or_404(Memory, id=memory_id)
    # Only allow owner or staff to delete
    if request.user == memory.owner or request.user.is_staff:
        memory.image.delete()  # delete the file from storage
        memory.delete()        # delete the database record
        messages.success(request, "Memory deleted successfully.")
    else:
        messages.error(request, "You do not have permission to delete this memory.")
    return redirect('gallery')


"""
@login_required
def gallery_view(request):
    memories = Memory.objects.all().order_by('-created_at')

    query = request.GET.get('q')
    if query:
        # Try to parse the query as a date (format: YYYY-MM-DD)
        date_obj = parse_date(query)
        memories = memories.filter(
            Q(caption__icontains=query) |
            Q(owner__username__icontains=query) |
            Q(created_at__date=date_obj) if date_obj else Q()
        )

    context = {
        'memories': memories
    }
    return render(request, 'gallery/gallery.html', context)
"""
