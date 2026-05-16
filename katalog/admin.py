from django.contrib import admin
from .models import Muallif, Janr, Kitob, KitobBahosi

@admin.register(Muallif)
class MuallifAdmin(admin.ModelAdmin):
    list_display = ['ism', 'familiya', 'tugilgan_yil']
    list_filter = ['tugilgan_yil']
    search_fields = ['ism', 'familiya']

@admin.register(Janr)
class JanrAdmin(admin.ModelAdmin):
    list_display = ['nomi']
    search_fields = ['nomi']

@admin.register(Kitob)
class KitobAdmin(admin.ModelAdmin):
    list_display = ['nomi', 'muallif', 'janr', 'nashr_yili', 'reyting', 'reyting_soni']
    list_filter = ['janr', 'nashr_yili', 'muallif']
    search_fields = ['nomi', 'muallif__ism', 'muallif__familiya']
    list_editable = ['reyting']
    readonly_fields = ['reyting_soni']

@admin.register(KitobBahosi)
class KitobBahosiAdmin(admin.ModelAdmin):
    list_display = ['kitob', 'baho', 'yaratilgan_sana']
    list_filter = ['baho']