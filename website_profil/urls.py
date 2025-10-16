# website_profil/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('', views.beranda, name='beranda'),
    path('profil/<slug:profil_slug>/', views.detail_profil_view, name='detail_profil'),
    path('berita/', views.daftar_berita, name='daftar_berita'),
    path('berita/<slug:slug>/', views.detail_berita, name='detail_berita'),
    path('kontak/', views.kontak, name='kontak'), 
    path('ekstrakurikuler/<slug:ekskul_slug>/', views.detail_ekskul_view, name='detail_ekskul'),
    path('program-unggulan/<slug:slug>/', views.detail_unggulan_view, name='detail_unggulan'),
    path('jurusan/<slug:slug>/', views.detail_jurusan_view, name='detail_jurusan'),
    path('tentang-kami/', views.halaman_tentang_kami_view, name='halaman_tentang_kami'),
]