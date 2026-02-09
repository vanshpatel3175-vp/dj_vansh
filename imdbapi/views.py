from django.shortcuts import render , HttpResponse

# Create your views here.
def movie_list(request):
    return HttpResponse("This is the movie list view.")

def movie_detail(request, pk):
        return HttpResponse('testing movie detail view')