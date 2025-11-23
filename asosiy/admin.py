from django.contrib import admin
from asosiy.models import *

@admin.register(Tur)
class TurAdmin(admin.ModelAdmin):
    list_display = ["id", "name"]

@admin.register(Mashina)
class MashinaAdmin(admin.ModelAdmin):
    list_display = ["id", "name"]
