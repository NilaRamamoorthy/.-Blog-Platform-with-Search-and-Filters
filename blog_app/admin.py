from django.contrib import admin
from .models import Post, Category

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "published_date")
    search_fields = ("title", "content")
    list_filter = ("category",)

admin.site.register(Category)
