from django.http import HttpResponse
from django.shortcuts import render
from django.views import View
from django.db.models import Q

from .models import Blog

class BlogsView(View):
    def get(self, request, *args, **kwargs):

        query = request.GET.get('query', '')  # Get the search query from the GET request

        if query:
            # Perform the search using Q objects and icontains for case-insensitive search
            blogs = Blog.objects.filter(
                Q(title__icontains=query) |
                Q(category__icontains=query) |
                Q(content__icontains=query)
            )
        else:

            blogs = Blog.objects.all().order_by('-pk')

        context = {
            "blogs": blogs
        }

        # Return data rendered with a template
        return render(
            request,
            "blogs/blogs.html",
            context
        )

class BlogDetailView(View):
    def get(self, request, pk, *args, **kwargs):
        
        blog = Blog.objects.get(pk=pk)
        blogs = Blog.objects.all().order_by('-pk')

        context = {
            "blog": blog,
            "blogs": blogs,
        }

        # Return data rendered with a template
        return render(
            request,
            "blogs/details.html",
            context
        )
