from django.contrib import admin

from app.models import MessageView, ProductView, BlogsView

# Register your models here.
admin.site.register(MessageView)
admin.site.register(ProductView)
admin.site.register(BlogsView)