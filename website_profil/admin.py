# website_profil/admin.py

from django.contrib import admin
from .models import Berita 
from .models import PengaturanTampilan
from .models import Ekstrakurikuler, TautanProfil, ProgramUnggulan, Jurusan, TentangKami

@admin.register(TautanProfil)
class TautanProfilAdmin(admin.ModelAdmin):
    list_display = ('judul', 'urutan', 'is_active', 'foto_halaman')
    list_editable = ('urutan', 'is_active')
    prepopulated_fields = {'slug': ('judul',)}
    list_filter = ('is_active',)
    search_fields = ('judul', 'deskripsi_konten')
    
@admin.register(ProgramUnggulan)
class ProgramUnggulanAdmin(admin.ModelAdmin):
    list_display = ('judul', 'urutan', 'is_active')
    prepopulated_fields = {'slug': ('judul',)}
    list_filter = ('is_active',)
    search_fields = ('judul', 'deskripsi_konten')

# Cara kustom untuk mendaftarkan Berita (disarankan)
class BeritaAdmin(admin.ModelAdmin):
    list_display = ('judul', 'tanggal_publikasi', 'penulis')
    list_filter = ('tanggal_publikasi', 'penulis')
    prepopulated_fields = {'slug': ('judul',)} # Membuat slug otomatis dari judul
    search_fields = ('judul', 'isi')
    date_hierarchy = 'tanggal_publikasi'

admin.site.register(Berita, BeritaAdmin)

class PengaturanTampilanAdmin(admin.ModelAdmin): 
    list_display = ('__str__', 'gambar_background',)
    
    # Batasi agar hanya bisa edit (tidak bisa tambah/hapus)
    def has_add_permission(self, request):
        return not PengaturanTampilan.objects.exists()
    
    def has_delete_permission(self, request, obj=None):
        return False # Tidak diizinkan menghapus

admin.site.register(PengaturanTampilan, PengaturanTampilanAdmin)

@admin.register(Ekstrakurikuler)
class EkstrakurikulerAdmin(admin.ModelAdmin):
    list_display = ('judul', 'is_active', 'foto_ekskul')
    list_filter = ('is_active',)
    # Field slug akan diisi otomatis dari judul
    prepopulated_fields = {'slug': ('judul',)}
    search_fields = ('judul', 'deskripsi_ekskul')


@admin.register(Jurusan)
class JurusanAdmin(admin.ModelAdmin):
    list_display = ('judul', 'urutan', 'is_active')
    prepopulated_fields = {'slug': ('judul',)}
    list_filter = ('is_active',)
    search_fields = ('judul', 'deskripsi_konten')
    
@admin.register(TentangKami)
class TentangKamiAdmin(admin.ModelAdmin):
    list_display = ('judul', 'terakhir_diubah')

    def has_add_permission(self, request):
        return not TentangKami.objects.exists()
    
    def has_delete_permission(self, request, obj=None):
        return False 