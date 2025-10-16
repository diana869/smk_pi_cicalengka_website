from django.shortcuts import render, get_object_or_404
from .models import Berita # Import Model Berita
from .models import TautanProfil
from .models import Ekstrakurikuler
from .models import ProgramUnggulan
from.models import Jurusan, TentangKami

def beranda(request):
    """Fungsi untuk menampilkan halaman Beranda/Home."""
    

    berita_terbaru = Berita.objects.all().order_by('-tanggal_publikasi')[:3]

    context = {
        'nama_sekolah': 'SMK PUTRA INDONESIA',
        'kota': 'Kota Ternate (Contoh)',
        'telepon': '3121451',
        'berita_terbaru': berita_terbaru, # Tambahkan data berita
    }

    context = {
        'berita_terbaru': berita_terbaru,
    }
    return render(request, 'website_profil/beranda.html', context)

# website_profil/views.py


# Catatan: Fungsi profil_sekolah ini mungkin merujuk ke halaman landing Profil 
# atau URL yang menggunakan ID. Jika Anda menggunakan sistem slug, sebaiknya 
# Anda arahkan URL ini ke detail_profil_view atau gunakan slug generik.
def profil_sekolah(request):
    """
    Menampilkan halaman profil sekolah generik, atau halaman landing.
    Kita ambil objek TautanProfil yang pertama (atau sesuai slug tertentu).
    """
    try:
        # Coba ambil TautanProfil dengan slug 'profil' atau yang paling pertama
        tautan = TautanProfil.objects.all().order_by('urutan').first() 
    except TautanProfil.DoesNotExist:
        tautan = None
        
    konteks_profil = {
        'judul_halaman': 'Profil Sekolah',
        'tautan': tautan # Mengganti 'data_profil' menjadi 'tautan'
    }
    # Perlu template baru: 'website_profil/profil_sekolah.html'
    return render(request, 'website_profil/profil_sekolah.html', konteks_profil)


def visi_misi(request):
    """
    Mengambil konten Visi dan Misi dari model TautanProfil menggunakan slug 'visi-misi'.
    """
    try:
        # Ambil konten yang slug-nya 'visi-misi'
        tautan = TautanProfil.objects.get(slug='visi-misi')
    except TautanProfil.DoesNotExist:
        tautan = None
        
    context = {
        'tautan': tautan # Mengganti 'data_profil' menjadi 'tautan'
    }
    
    # Template visi_misi.html harus menggunakan variabel 'tautan'
    return render(request, 'website_profil/visi_misi.html', context)


def struktur_organisasi_view(request):
    """
    Mengambil konten Struktur Organisasi dari model TautanProfil menggunakan slug 'struktur-organisasi'.
    """
    try:
        # Ambil konten yang slug-nya 'struktur-organisasi'
        tautan = TautanProfil.objects.get(slug='struktur-organisasi')
    except TautanProfil.DoesNotExist:
        tautan = None
        
    context = {
        'tautan': tautan # Mengganti 'data_profil' menjadi 'tautan'
    }
    
    # Template struktur_organisasi.html harus menggunakan variabel 'tautan'
    return render(request, 'website_profil/struktur_organisasi.html', context)


# FUNGSI TAMBAHAN: Detail Generik (jika Anda ingin view tunggal untuk semua slug)
def detail_profil_view(request, profil_slug):
    """
    View generik untuk Tautan Profil (digunakan di urls.py untuk /profil/<slug>/)
    """
    tautan = get_object_or_404(TautanProfil, slug=profil_slug, is_active=True)
    
    context = {
        'tautan': tautan,
        'title': tautan.judul,
    }
    
    return render(request, 'website_profil/detail_profil.html', context)



def daftar_berita(request):
    semua_berita = Berita.objects.all().order_by('-tanggal_publikasi')
    context = {'semua_berita': semua_berita}
    
    return render(request, 'website_profil/daftar_berita.html', context)


def detail_berita(request, slug):
    berita = get_object_or_404(Berita, slug=slug)
    
    context = {'berita': berita}
    
    return render(request, 'website_profil/detail_berita.html', context)

def kontak(request):
    link_embed_resmi = "https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3960.2070989780045!2d107.83253739999999!3d-6.9848678999999985!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x2e68c5c1bee95ee3%3A0x96fe117d843d1e7!2sSMK%20Putra%20Indonesia!5e0!3m2!1sid!2sid!4v1759458459628!5m2!1sid!2sid></iframe>" 
    
    context = {
        'alamat': 'Jl. H. Djuanda, Desa Cikuya,Kec.Cicalengka,kab.Bandung',
        'telepon': '082118311674',
        'email': 'info@smkpi.sch.id',
        
        
        'link_maps': link_embed_resmi, 
        
    }
    return render(request, 'website_profil/kontak.html', context)


# Fungsi untuk menampilkan detail satu halaman ekskul
def detail_ekskul_view(request, ekskul_slug):
    ekskul = get_object_or_404(Ekstrakurikuler, slug=ekskul_slug, is_active=True)
    
    context = {
        'ekskul': ekskul,
        'title': f"Ekstrakurikuler {ekskul.judul}", # Judul dinamis
    }
    
    return render(request, 'website_profil/detail_ekskul.html', context)

# --- Tambahkan atau pastikan fungsi untuk Navbar tersedia ---

# Fungsi untuk mengirim daftar ekskul ke semua template (untuk Navbar Dropdown)
# Anda bisa menggunakan Context Processor, namun ini adalah cara sederhana di View
def daftar_ekskul_view(request):
    # Mengambil semua ekskul yang aktif
    daftar_ekskul = Ekstrakurikuler.objects.filter(is_active=True) 
    # ... render halaman utama ekskul, atau gunakan ini di context processor ...
    
    # Untuk kebutuhan dropdown, biasanya kita gunakan Context Processor (lihat bagian berikutnya)
    pass

def detail_unggulan_view(request, slug):
    tautan = get_object_or_404(ProgramUnggulan, slug=slug)
    context = {
        'tautan': tautan # Menggunakan variabel 'tautan' agar bisa memakai template yang sama (detail_profil.html)
    }
    # Render menggunakan template baru: detail_unggulan.html
    return render(request, 'website_profil/detail_unggulan.html', context)

def detail_jurusan_view(request, slug):
    tautan = get_object_or_404(Jurusan, slug=slug)
    context = {
        # Menggunakan variabel 'tautan' agar bisa memakai template yang sama (detail_unggulan.html)
        'tautan': tautan 
    }
    # Render menggunakan template yang sama dengan Program Unggulan: detail_unggulan.html
    return render(request, 'website_profil/detail_jurusan.html', context)

def halaman_tentang_kami_view(request):
    try:
        # Ambil objek pertama/tunggal
        data_tentang_kami = TentangKami.objects.first()
    except:
        data_tentang_kami = None
        
    context = {
        'data_tentang_kami': data_tentang_kami,
        'title': 'Tentang Kami'
    }
    # Render menggunakan template baru: halaman_tentang_kami.html
    return render(request, 'website_profil/halaman_tentang_kami.html', context)