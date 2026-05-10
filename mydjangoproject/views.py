#this file is developed by sarif

from django.http import HttpResponse
from django.shortcuts import render

def index(request):

    return render(request,"index.html")

def analyze(request):
    djtext=request.POST.get('text','default')
    removepunc=request.POST.get('removepunc','off')
    punctuations='''!()-[]{};:'"\,<>./?@#$%^&*_~''' 
    analyzed_text=""    
    if removepunc=="on":
        for char in djtext:
            if char not in punctuations:
                analyzed_text=analyzed_text+char
    else:
        analyzed_text=djtext
    analyzed_text=analyzed_text
    return render(request,"analyze.html",{'purpose':'remove punctuation','analyzed_text':analyzed_text})
def about(request):
    return HttpResponse("hello about django")



def ex1(request):
    s = '''
    <h2>Navigation Bar</h2>
    <a href="https://www.youtube.com/playlist?list=PLu0W_9lII9ah7DDtYtflgwMwpT3xmjXY9">Django Code With Harry Bhai</a><br>
    <a href="https://www.facebook.com/">Facebook</a><br>
    <a href="https://www.flipkart.com/">Flipkart</a><br>
    <a href="https://www.hindustantimes.com/">News</a><br>
    <a href="https://www.google.com/">Google</a><br>
    '''
    return HttpResponse(s)