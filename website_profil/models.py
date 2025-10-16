# website_profil/models.py

from django.db import models
from django.utils import timezone # Import untuk menggunakan waktu saat ini
from django.utils.text import slugify
from django.urls import reverse 
from django.template.defaultfilters import slugify
from django.core.exceptions import ValidationError 


class TautanProfil(models.Model):
    judul = models.CharField(max_length=100, unique=True, verbose_name="Nama Tautan/Halaman")
    slug = models.SlugField(unique=True, help_text="Slug URL untuk halaman ini.")
    deskripsi_konten = models.TextField(
        verbose_name="Deskripsi Lengkap Halaman",
        help_text="Isi konten halaman ini (misal: Visi dan Misi, Sejarah, Struktur Organisasi)."
    )
    
    foto_halaman = models.ImageField(
        upload_to='profil/',
        blank=True,
        null=True,
        verbose_name="Foto Utama Halaman (Opsional)"
    )
    
    urutan = models.IntegerField(default=0, verbose_name="Nomor Urut Tampil")
    is_active = models.BooleanField(default=True)
    
    
    class Meta:
        verbose_name_plural = "Daftar Halaman Profil"
        ordering = ['urutan', 'judul']

    def __str__(self):
        return self.judul

    def get_absolute_url(self):
        # Asumsi URL Anda menggunakan format /profil/slug-tautan/
        return reverse('detail_profil', args=[self.slug])

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.judul)
        super().save(*args, **kwargs)
                                     
class ProgramUnggulan(models.Model):
    judul = models.CharField(max_length=100, unique=True, verbose_name="Nama Program Unggulan")
    slug = models.SlugField(unique=True, help_text="Slug URL untuk halaman ini.")
    deskripsi_konten = models.TextField(
        verbose_name="Deskripsi Lengkap Program",
        help_text="Contoh: Tata cara pelaksanaan Sholat Dhuha, tujuan, dan dokumentasi."
    )
    
    foto_utama = models.ImageField(
        upload_to='program_unggulan/', # Ubah folder upload ke 'program_unggulan/'
        blank=True,
        null=True,
        verbose_name="Foto Utama Program (Opsional)"
    )
    
    urutan = models.IntegerField(default=0, verbose_name="Nomor Urut Tampil")
    is_active = models.BooleanField(default=True)
    
    
    class Meta:
        verbose_name_plural = "Daftar Program Unggulan"
        ordering = ['urutan', 'judul']

    def __str__(self):
        return self.judul

    def get_absolute_url(self):
        # Gunakan nama URL 'detail_unggulan'
        return reverse('detail_unggulan', args=[self.slug])

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.judul)
        super().save(*args, **kwargs)
        
class Berita(models.Model):
    judul = models.CharField(max_length=200)
    slug = models.SlugField(max_length=250, unique=True, null=True, blank=True)
    isi = models.TextField()
    tanggal_publikasi = models.DateTimeField(default=timezone.now)
    penulis = models.CharField(max_length=100, default='Admin SMK PI')
    foto_utama = models.ImageField(upload_to='berita/', null=True, blank=True)

    class Meta:
        ordering = ['-tanggal_publikasi'] # Urutkan berita dari yang terbaru

    def __str__(self):
        return self.judul

    def get_absolute_url(self):
        # Digunakan untuk mendapatkan URL detail berita
        from django.urls import reverse
        return reverse('detail_berita', args=[self.slug])
    
class PengaturanTampilan(models.Model):
    # Gambar latar belakang untuk body
    gambar_background = models.ImageField(
        upload_to='settings/background/',
        verbose_name="Gambar Latar Belakang (Body)",
        help_text="Unggah gambar yang akan menjadi latar belakang semua halaman.",
        null=True, blank=True
    )


# Model Ekstrakurikuler
class Ekstrakurikuler(models.Model):
    # Nama ekskul, akan muncul di menu dropdown (misal: Silat, Pramuka)
    judul = models.CharField(max_length=100, unique=True)
    # Digunakan untuk URL yang bersih (misal: /ekskul/silat/)
    slug = models.SlugField(unique=True, help_text="Diisi otomatis berdasarkan Judul")
    # Foto utama ekskul
    foto_ekskul = models.ImageField(
        upload_to='ekskul/',
        blank=True,
        null=True,
        verbose_name="Foto Utama Ekstrakurikuler"
    )
    # Deskripsi panjang ekskul, bisa diisi sejarah, jadwal, dll.
    deskripsi_ekskul = models.TextField(
        verbose_name="Deskripsi Lengkap"
    )
    # Status, apakah ekskul aktif ditampilkan atau tidak
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name_plural = "Daftar Ekstrakurikuler"
        ordering = ['judul']

    def __str__(self):
        return self.judul

    def get_absolute_url(self):
        # Digunakan untuk mendapatkan URL detail ekskul
        return reverse('detail_ekskul', args=[self.slug])
    
# Tambahkan import dan logic save jika belum ada:
from django.template.defaultfilters import slugify

def save(self, *args, **kwargs):
    if not self.slug:
        self.slug = slugify(self.judul)
    super().save(*args, **kwargs)
    

class Jurusan(models.Model):
    judul = models.CharField(max_length=100, unique=True, verbose_name="Nama Jurusan")
    slug = models.SlugField(unique=True, help_text="Slug URL untuk halaman ini.")
    deskripsi_konten = models.TextField(
        verbose_name="Deskripsi Lengkap Jurusan",
        help_text="Isi konten tentang Visi Misi Jurusan, Prospek Kerja, dan Materi yang dipelajari."
    )
    
    foto_utama = models.ImageField(
        upload_to='jurusan/', # Folder upload khusus untuk jurusan
        blank=True,
        null=True,
        verbose_name="Foto Utama Jurusan (Opsional)"
    )
    
    urutan = models.IntegerField(default=0, verbose_name="Nomor Urut Tampil")
    is_active = models.BooleanField(default=True)
    
    class Meta:
        verbose_name_plural = "Daftar Jurusan"
        ordering = ['urutan', 'judul']

    def __str__(self):
        return self.judul

    def get_absolute_url(self):
        # Gunakan nama URL 'detail_jurusan'
        return reverse('detail_jurusan', args=[self.slug])

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.judul)
        super().save(*args, **kwargs)
        
class TentangKami(models.Model):
    judul = models.CharField(max_length=150, default="Tentang Sekolah Kami", verbose_name="Judul Halaman")
    
    deskripsi_utama = models.TextField(
        verbose_name="Deskripsi Lengkap/Sejarah Sekolah",
        help_text="Isi konten utama halaman Tentang Kami."
    )
    
    foto_sekolah = models.ImageField(
        upload_to='tentang_kami/',
        blank=True,
        null=True,
        verbose_name="Foto Utama Sekolah/Gedung"
    )
    
    # --- PENINGKATAN: Tambahkan field auto_now untuk list_display di admin ---
    terakhir_diubah = models.DateTimeField(auto_now=True) 
    # --- Anda bisa menambahkan field ini jika ingin menampilkan waktu update di Admin ---
    
    class Meta:
        verbose_name_plural = "Tentang Kami (Hanya Boleh 1 Entri)"
        verbose_name = "Tentang Kami"

    def __str__(self):
        return self.judul

    def get_absolute_url(self):
        # Digunakan untuk tautan di navbar
        return reverse('halaman_tentang_kami') 

    # Mencegah pembuatan lebih dari satu objek
    def save(self, *args, **kwargs):
        # Logika pembatasan objek hanya satu
        if not self.pk and TentangKami.objects.exists():
            raise ValidationError('Hanya boleh ada satu objek TentangKami. Silakan edit objek yang sudah ada.')
        super().save(*args, **kwargs)