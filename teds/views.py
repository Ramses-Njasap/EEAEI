from django.http import HttpResponse
from django.shortcuts import render
from django.views import View
from .models import TedCategoryTopic, TedCategory, Ted

class TedsView(View):
    def get(self, request, *args, **kwargs):
        category = request.GET.get('category', None)
        categories = TedCategory.objects.order_by('?')[:15]

        if category:
            # Perform the search using exact match for the category name
            _categories = TedCategory.objects.filter(name=category)

            # Retrieve topics from the matched categories
            topics = TedCategoryTopic.objects.filter(
                tedcategory__in=_categories
            ).distinct().order_by('?')[:15]

            # Replace `...` with logic for filtering TEDs based on category or topics
            teds = Ted.objects.filter(category__in=_categories).order_by('?')[:15]

        else:
            topics = TedCategoryTopic.objects.order_by('?')[:15]
            teds = Ted.objects.order_by('?')[:15]  # Or some other logic for default TEDs

        context = {
            "categories": categories,
            "topics": topics,
            "teds": teds
        }

        # Return data rendered with a template
        return render(
            request,
            "teds/teds.html",
            context
        )
