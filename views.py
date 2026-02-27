from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib import messages
from .models import Note

def indexView(req):
    return render(req, "index.html")
def aboutView(req):
    return render(req, "about.html")
def saveDataView(req):
    print(req.POST)
    title = req.POST.get("title", "")
    description = req.POST.get("description", "")

    if not title or not description:
            messages.error(req, "Fill all details")
            return redirect("/")
    
    note = Note(title = title, description= description)
    note.save()
    messages.success(req, "Detail saved")
    return redirect("/")