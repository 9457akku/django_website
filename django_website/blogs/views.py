from django.shortcuts import render
from django.http import HttpResponse, HttpResponseNotFound
from django.urls import reverse


blog_title = {
    "django": "<h1>Django Blog</h1>",
    "python": "<h1>Python Blog</h1>",
    "django-basics": "<h1>django basics</h1>",
    "python-oops": "<h1>python object oriented</h1>",
}


# Create your views here.

def homepage(request):
    return render(request, "blogs/index.html")

def allblogs(request):
    text = ""
    for blog in blog_title.keys():
        text += f"<li><a href='{reverse("blogposts",args=[blog])}'>{blog}</li>"
    return HttpResponse(text)

def blogposts(request, blog):
    try:
        res = blog_title[blog]
    except Exception:
        return HttpResponseNotFound("<h1>404 file not found</h1>")
    else:
        return HttpResponse(res)
