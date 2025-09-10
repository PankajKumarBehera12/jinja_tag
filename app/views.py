from django.shortcuts import render

# Create your views here.
def jinja(request):
    d = {'name': 'Pankaj', 'age': 24, 'a': 10, 'b' : 20, 'c' : 30, 'd' : 40 , 'e': 40}
    return render(request, 'jinja.html', d)