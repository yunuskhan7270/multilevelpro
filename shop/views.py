from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return HttpResponse("This is the shop index page.")

def detail(request, post_id):
    return HttpResponse(f"This is the detail page for shop post {post_id}.")
