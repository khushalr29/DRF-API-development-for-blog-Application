from django.contrib import admin
from .models import Category , Post

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)
    list_filter  = ('name',)

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('id' , 'title' , 'created_at' , 'author' ,'category')
    search_fields = ('title' , 'created_at' , 'category' , 'author')
    list_filter = ('created_at' , 'category' , 'author')
    readonly_fields= ('created_at',)
    ordering = ('-created_at',)
    