from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return HttpResponse("This is the testapp1 index page.")

def detail(request, post_id):
    return HttpResponse(f"This is the detail page for testapp1 post {post_id}.")
