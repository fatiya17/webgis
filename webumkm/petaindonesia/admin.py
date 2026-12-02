from django.contrib import admin

from .models import Provinsi, Kabkota


# register model provinsi ke django admin
@admin.register(Provinsi)
class ProvinsiAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'alt_name', 'latitude', 'longitude')
    search_fields = ('id', 'name', 'alt_name')
    ordering = ('id',)


# register model kabkota ke django admin
@admin.register(Kabkota)
class KabkotaAdmin(admin.ModelAdmin):
    list_display = ('id', 'province', 'name', 'alt_name', 'latitude', 'longitude')
    list_filter = ('province',)
    search_fields = ('id', 'name', 'alt_name', 'province__name')
    ordering = ('id',)
