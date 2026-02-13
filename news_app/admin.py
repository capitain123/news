from django.contrib import admin
from . import models
# Register your models here.

admin.site.register(models.Category)

@admin.register(models.News)
class NewAdmin(admin.ModelAdmin):
    list_display = ["id", "title", "category" , "status", "created_time"]
    list_filter = ["id", "status"]
    prepopulated_fields = {"slug": ("title",)}
    search_fields = ["title",]


@admin.register(models.ContactAdmin)
class NewContact(admin.ModelAdmin):
    list_display = ("name", "email", "created_time")
    search_fields = ("name", "email")