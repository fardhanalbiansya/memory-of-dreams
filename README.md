# Memory of Dreams

HTML dan CSS menyediakan antarmuka; Python dengan Flask menangani jurnal dan tafsir mimpi. Data jurnal disimpan di `dreams.json` pada folder proyek.

## Menjalankan di Windows

1. Pasang Python 3 jika belum tersedia.
2. Buka PowerShell di folder proyek.
3. Pasang dependensi:

   ```powershell
   python -m pip install -r requirements.txt
   ```

4. Jalankan server:

   ```powershell
   python "memory of dreams.py"
   ```

5. Buka <http://127.0.0.1:5000> di browser. Biarkan jendela PowerShell tetap terbuka selama aplikasi digunakan.

Jangan membuka `index.html` langsung dari File Explorer; halaman perlu dilayani Flask agar permintaan API dapat terhubung. Catatan lama pada `dreams.txt` akan dimigrasikan otomatis saat server pertama kali dijalankan, jika `dreams.json` belum ada.
