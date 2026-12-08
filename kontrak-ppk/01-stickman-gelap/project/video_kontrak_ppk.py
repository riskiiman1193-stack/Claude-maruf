"""Video Ads Kit Pelaksanaan Kontrak PPK (LKPP 3/2026) — stickman gelap.
python3 work/video_kontrak_ppk.py work/words.json work/voice.wav proj_kontrak_ppk
NASKAH: lihat work/naskah.txt"""
import os, sys
sys.path.insert(0, os.path.expanduser("~/studio-video"))
from stickman_lib import Video

v = Video(*sys.argv[1:4], tag="LKPP 3/2026")
at = v.at
v.potong(s1a=0, s1b=at("Pelaksanaan"), s1c=at("Ada"), s2=at("Pertama"), s3=at("Kedua"), s4=at("Ketiga"), s5=at("Keempat"),
         s6a=at("Kelima"), s6b=at("Berkas"), s6c=at("Begitu"), s7=at("Semuanya"), s8=at("Klik"))
v.css(".tln{width:220px;margin-left:-50px}.tln-m{font-size:40px;white-space:nowrap}.tln-s{margin-left:0;width:220px}")
LABEL = ["BA &amp; SPMK", "PROGRES", "UANG MUKA", "DENDA", "REGISTER"]

v.hook_stempel("s1a", "PEMBAYARAN TERMIN", "BERITA ACARA", "Pemeriksaan Pekerjaan<br>Pembayaran Termin", "PPK",
               t_turun=at("termin"), t_tahan=at("Tahan"))
v.dua_pintu("s1b", "ACUAN PELAKSANAAN KONTRAK", ("PERATURAN<br>LKPP 3/2026", "ACUAN BARU"), ("BERITA ACARA<br>FORMAT LAMA", "TERTINGGAL"),
            t_tanya=at("Pelaksanaan") + .3, t_kiri=at("LKPP"), t_kanan=at("Format"), warna_kiri="#F5B820", warna_kanan="#E5484D")
v.papan("s1c", "5 CEK WAJIB", "Sebelum Setujui Termin Penyedia", LABEL, "4 biasanya diingat · 1 sering kelewat",
        t_kertas=at("lima"), t_centang=at("Empat"), t_sorot=at("Satu"), t_goyang=at("kelewat"))
v.jemuran_dokumen("s2", "01 · BERITA ACARA &amp; SPMK", [("BERITA ACARA", at("berita")), ("SPMK", at("SPMK")), ("FORMAT TERBARU", at("terbaru"))])
v.jemuran_hasil("s3", "02 · PROGRES LAPANGAN", [("SESUAI", "✓", "sesuai rencana", at("Sesuai", 2)), ("WASPADA", "!", "perlu dipantau", at("waspada")),
                ("TERLAMBAT", "×", "tertinggal rencana", at("terlambat"))], subjudul="rencana vs realisasi")
v.linimasa("s4", "03 · UANG MUKA &amp; JAMINAN", [("UANG MUKA", "cair", at("uang")), ("ANGSURAN", "kembali", None), ("JAMINAN", "berakhir", at("berakhirnya"))],
           t_isi=at("jaminan"), catatan="batas berakhir mudah terlewat", t_catatan=at("terlewat"))
v.satu_ke_banyak("s5", "04 · DENDA KETERLAMBATAN", ("KONTRAK", "Permil<br>denda"),
                 [("HARI TELAT", at("keterlambatan") + .3), ("DENDA/HARI", at("Hitung") + .1), ("SURAT DENDA", at("permil"))], t_centang=at("kontrak", 2))
v.papan_callback("s6a", "05 · REGISTER INDUK", "Sebelum Setujui Termin Penyedia", LABEL, "REGISTER<br>INDUK",
                 t_maju=at("kelewat", 2), t_teks=at("register"))
v.menumpuk("s6b", "05 · REGISTER INDUK", "BERKAS KONTRAK", "TERSEBAR", ["SPMK", "BA", "ADENDUM"], "tercecer!",
           t_cap=at("tersebar"), t_jatuh=at("banyak"), t_teks=at("tempat") + .1, pile=6)
v.gedung_amplop("s6c", "05 · REGISTER INDUK", "APIP", "Minta<br>Kronologi", ("DARI NOL", "tanpa register induk"),
                t_amplop=at("APIP"), t_hilang=at("paket"), t_register=at("menyusunnya"))
v.produk_folder("s7", "KIT KONTRAK PPK", ["00 Mulai di Sini", "01 Kendali Kontrak", "02 Progres &amp; Bayar", "03 Adendum &amp; Denda", "04 Serah Terima", "05 Alat Excel"],
                "Kit Pelaksanaan Kontrak PPK", "Mengacu LKPP 3/2026",
                [("<b>28</b> dokumen Word", at("delapan")), ("<b>2</b> alat Excel", at("dua", 4)), ("siap edit", at("siap"))])
v.cta_kartu("s8", "CEK ISINYA", "Kit Pelaksanaan Kontrak PPK", "Mengacu LKPP 3/2026", ("30 file", "siap edit"), ["28 Word", "2 Excel", "6 folder"],
            "Template &amp; draf siap edit. Sesuaikan dengan kontrak dan kebijakan instansi.", "Lihat Isi Kitnya →",
            t_klik=at("tombol"), t_panah=at("bawah"))
v.build(key=["Tahan", "termin", "LKPP", "lima", "kelewat", "Sesuai", "waspada", "terlambat", "jaminan", "denda", "permil", "register",
             "APIP", "nol", "Kit", "Word", "Excel", "Klik", "sekarang"],
        cover=at("lima") + 1.5)
