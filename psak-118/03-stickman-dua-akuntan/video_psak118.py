"""Kit Transisi PSAK 118 · pola B (dua orang, satu dokumen) · tema marun · tokoh ungu-hijau · variasi 3 · suara Hendra."""
import os, sys; sys.path.insert(0, os.path.expanduser("~/studio-video"))
from stickman_pola2 import VideoPola2
v = VideoPola2(*sys.argv[1:4], tag="PSAK 118", theme="marun", look="ungu-hijau", variasi=3); at = v.at
LAB = ("AKUNTAN A", "AKUNTAN B")
v.potong(s1=0, s2=at("Bedanya"), s3=at("Mulai"), s4=at("Akuntan", 2), s5=at("Angka"), s6=at("Akuntan", 3),
         s7=at("Lalu"), s8=at("Akuntan", 4), s9=at("Folder", 2), s10=at("Klik"))
v.dua_meja("s1", None, t_vs=at("akuntan") + .05, t_sama=at("sama"), t_lolos=at("lolos"), t_catatan=at("penuh"),
           doc="LABA RUGI", lab=LAB, stempel="LOLOS<br>REVIU", catatan=("revisi", "subtotal?", "sumber?"))
v.dua_jalur("s2", "BEDANYA DI MANA?", t_peng=at("Bedanya") + .05, t_bukan=at("bukan"), t_alur=at("Bedanya", 2), t_cek=at("dicek"), lab=LAB)
v.kartu_aturan("s3", "MULAI 1 JANUARI 2027", t_card=at("Mulai") + .1, t_no=at("keuangan"), t_chips=at("seratus"),
               judul="STANDAR AKUNTANSI", nomor="118", label="WAJIB UNTUK LK 2027",
               chips=("GANTI PSAK 201", "SUBTOTAL BARU", "UKTM DI CALK"))
v.ceklis_klip("s4", "01-02 · SUBTOTAL BARU", "CEK SEBELUM KIRIM",
              [("LABA OPERASI", at("ada")), ("SEBELUM PENDANAAN", at("ada", 2))], hero_left=True)
v.ceklis_klip("s5", "03-04 · KOMPARATIF &amp; UKTM", "SAJIAN &amp; CATATAN",
              [("KOMPARATIF 2026", at("ulang")), ("UKTM DI CALK", at("catatan", 2))], hero_left=False)
v.dokumen_kembali("s6", "AKUNTAN B · LANGSUNG KIRIM", t_langsung=at("langsung"), t_kirim=at("kirim"), t_ukpbj=at("auditor"),
                  t_balik=at("Laporannya"), t_biaya=at("PSAK", 2), t_catatan=at("satu", 5),
                  tujuan="AUDITOR", tombol="KIRIM", baris="KERANGKA PSAK 201", cap="CATATAN", doc="LABA RUGI")
v.gedung_amplop("s7", "AUDITOR DATANG", "AUDIT", "Minta<br>Bukti", ("DICARI", "daftar bukti"),
                t_amplop=at("meminta") - .2, t_hilang=at("bukti") + .3, t_register=at("bukti") + .45)
v.dua_pencarian("s8", "SAAT DIMINTA BUKTI", t_buka=at("membuka"), t_cari=at("mencari"), lab=LAB, judul="DAFTAR BUKTI")
v.produk_folder("s9", "KIT TRANSISI PSAK 118",
                ["00 Mulai di Sini", "01 Pemetaan", "02 Template", "03 Checklist", "04 Bukti Audit", "05 Alat Excel"],
                "Kit Transisi PSAK 118", "Efektif 1 Januari 2027",
                [("<b>20</b> dokumen Word", at("Dua", 7)), ("<b>3</b> alat Excel", at("tiga")), ("siap edit", at("siap"))])
v.cta_kartu("s10", "CEK ISINYA", "Kit Transisi PSAK 118", "Efektif 1 Januari 2027", ("23 file", "siap edit"),
            ["20 Word", "3 Excel", "5 folder"],
            "Template &amp; draf siap edit, bukan jaminan lolos audit. Sesuaikan dengan data entitas kamu.",
            "Lihat Isi Kitnya →", t_klik=at("bawah"), t_panah=at("bawah") + .1)
v.build(key=["Dua", "lolos", "catatan", "dicek", "PSAK", "ada", "ulang", "UKTM", "satu", "Klik"], cover=at("penuh") + .5)
