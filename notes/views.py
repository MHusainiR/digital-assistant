from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Note
from openai import OpenAI
from django.conf import settings

@login_required
def note_list(request):
    notes = Note.objects.filter(user=request.user)
    return render(request, 'notes/list.html', {'notes': notes})

@login_required
def note_create(request):
    if request.method == 'POST':
        title = request.POST['title']
        content = request.POST['content']
        Note.objects.create(
            user=request.user,
            title=title,
            content=content
        )
        return redirect('note_list')
    return render(request, 'notes/create.html')

@login_required
def note_edit(request, id):
    note = get_object_or_404(Note, id=id, user=request.user)

    if request.method == 'POST':
        note.title = request.POST['title']
        note.content = request.POST['content']
        note.save()
        return redirect('note_list')

    return render(request, 'notes/edit.html', {'note': note})


@login_required
def note_delete(request, id):
    note = get_object_or_404(Note, id=id, user=request.user)
    note.delete()
    return redirect('note_list')

@login_required
def ai_comment(request):
    if request.method != 'POST':
        return redirect('note_list')

    notes = Note.objects.filter(user=request.user)

    if not notes.exists():
        return redirect('note_list')

    combined_notes = "\n\n".join(
        f"- {note.title}: {note.content}" for note in notes
    )

    client = OpenAI(api_key=settings.OPENAI_API_KEY)

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "system",
                "content": "Anda adalah asisten yang memberikan komentar reflektif terhadap catatan pengguna."
            },
            {
                "role": "user",
                "content": f"Berikan komentar dari catatan berikut:\n{combined_notes}"
            }
        ]
    )

    ai_text = response.choices[0].message.content

    return render(request, 'notes/ai_result.html', {
        'ai_text': ai_text
    })
