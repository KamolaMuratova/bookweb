from django.urls import path
from . import views

app_name = 'katalog'

urlpatterns = [
    # Asosiy kitob URL'lari
    path('', views.KitobListView.as_view(), name='kitob_list'),  # MUHIM: name='kitob_list'
    path('kitob/<int:pk>/', views.KitobDetailView.as_view(), name='kitob_detail'),
    path('kitob/yangi/', views.KitobCreateView.as_view(), name='kitob_create'),
    path('kitob/<int:pk>/tahrirlash/', views.KitobUpdateView.as_view(), name='kitob_update'),
    path('kitob/<int:pk>/ochirish/', views.KitobDeleteView.as_view(), name='kitob_delete'),
    path('kitob/<int:pk>/baho/', views.baho_qoshish, name='baho_qoshish'),

    # Muallif URL'lari
    path('mualliflar/', views.MuallifListView.as_view(), name='muallif_list'),
    path('muallif/yangi/', views.MuallifCreateView.as_view(), name='muallif_create'),

    # Janr URL'lari
    path('janr/yangi/', views.JanrCreateView.as_view(), name='janr_create'),

    # Top kitoblar
    path('top-kitoblar/', views.TopKitoblarView.as_view(), name='top_kitoblar'),
]