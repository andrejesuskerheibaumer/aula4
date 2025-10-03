from django.contrib import admin
from .models import vendedor

# Register your models here.
@admin.register(vendedor)
class VendedorAdmin(admin.ModelAdmin):
    list_display = ('nome', 'email', 'idade', 'ativo')
    search_fields = ('nome', 'email')