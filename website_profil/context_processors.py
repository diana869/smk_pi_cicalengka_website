# website_profil/context_processors.py

from .models import PengaturanTampilan
from .models import Ekstrakurikuler, TautanProfil, ProgramUnggulan, Jurusan

def settings_context(request):
    """Menambahkan objek PengaturanTampilan ke konteks semua template."""
    try:
        settings = PengaturanTampilan.objects.first() 
    except Exception:
        settings = None

    return {
        'SITE_SETTINGS': settings
    }
    
def navbar_data(request):
    
    ekskul_aktif = Ekstrakurikuler.objects.filter(is_active=True)
   
    tautan_profil_aktif = TautanProfil.objects.filter(is_active=True).order_by('urutan')

    program_unggulan_aktif = ProgramUnggulan.objects.filter(is_active=True).order_by('urutan')
    
    Jurusan_aktif = Jurusan.objects.filter(is_active=True).order_by('urutan')
    
    
    return {
        'DAFTAR_EKSKUL': ekskul_aktif, # Variabel yang digunakan di base.html
        'TAUTAN_PROFIL': tautan_profil_aktif, # Variabel yang digunakan di base.html
        'PROGRAM_UNGGULAN': program_unggulan_aktif,
        'DAFTAR_JURUSAN' : Jurusan_aktif,
    }