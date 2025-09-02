from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Post, Category

def post_list(request):
    search_query = request.GET.get("search", "")
    category_filter = request.GET.get("category", "")

    posts = Post.objects.all().order_by("-published_date")

    # Apply search
    if search_query:
        posts = posts.filter(
            Q(title__icontains=search_query) | Q(content__icontains=search_query)
        )

    # Apply category filter
    if category_filter:
        posts = posts.filter(category__id=category_filter)

    # Pagination
    paginator = Paginator(posts, 5)  # 5 posts per page
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    categories = Category.objects.all()

    context = {
        "page_obj": page_obj,
        "categories": categories,
        "search_query": search_query,
        "category_filter": category_filter,
    }
    return render(request, "blog_app/post_list.html", context)
