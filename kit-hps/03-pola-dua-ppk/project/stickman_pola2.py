"""stickman_pola2.py — POLA CERITA 2 "Dua orang, satu dokumen" + tema warna indigo (tanpa penonton).

Subclass dari stickman_lib.Video. Scene lama (gedung_amplop, produk_folder, cta_kartu, dst.) tetap bisa dipakai,
hanya transisinya, latar, palet, dan posisi caption diganti supaya tidak terbaca sebagai video yang sama.

    from stickman_pola2 import VideoPola2
    v = VideoPola2(words, voice, out, tag="LKPP 3/2026")
    v.dua_meja(...), v.dua_jalur(...), v.kartu_aturan(...), v.ceklis_klip(...), v.lembar_hps(...),
    v.dokumen_kembali(...), v.dua_pencarian(...)
"""
import os, sys
sys.path.insert(0, os.path.expanduser("~/studio-video"))
import stickman_lib as L
from stickman_lib import Video, RED, GRN, LINE, DOCL, spot

CY = "#52D6FF"                                   # aksen utama (pengganti kuning)
A_COL, B_COL = "#22A88F", "#F07C3E"              # PPK A (teal) dan PPK B (oranye)
A_LOOK = dict(shirt=A_COL, pants="#1E2A4A", hair="#17171B", skin="#E2B48C")
B_LOOK = dict(shirt=B_COL, pants="#3A2A20", hair="#4A3020", skin="#C98F63")

THEME = {  # warna lama -> warna tema
    "#0A0A0C": "#0B0830", "#17171B": "#2A2172", "#141418": "#120C3B", "#121216": "#161047", "#111114": "#161047",
    "#151519": "#161047", "#101014": "#161047", "#111115": "#161047", "#3E3E46": "#4A4392", "#3A3A42": "#4A4392",
    "#4A4A52": "#5A53A8", "#3A3A40": "#5A53A8", "#55555C": "#6C66B8", "#6A6A72": "#6C66B8", "#2C2C33": "#2E2870",
    "#222228": "#2E2870", "#F5B820": CY, "rgba(245,184,32,": "rgba(82,214,255,", "#E3B85A": "#5CD6F0", "#C9A24A": "#3AAFCB",
    "rgba(255,176,70,.16)": "rgba(120,150,255,.20)", "rgba(255,214,140,.08)": "rgba(160,170,255,.09)",
}

CSS2 = f"""
.floor,.floorg{{display:none}}
.tagtl{{left:auto;right:60px}}
.pill{{left:60px;right:auto;margin:0;top:232px}}
.caps{{top:1540px}}
.cw{{font:900 78px/150px Inter;text-transform:uppercase;letter-spacing:.01em;text-shadow:0 4px 22px rgba(5,3,30,.98),0 0 5px rgba(5,3,30,.95)}}
.lanebg{{background:linear-gradient(rgba(255,255,255,.07),rgba(255,255,255,.02));border:2px solid #4A4392;border-radius:26px}}
.lchip{{font:900 30px Inter;color:#0B0830;padding:8px 20px;border-radius:10px;letter-spacing:.06em}}
.fl{{height:3px;background:#5A53A8;border-radius:2px}}
.dcard{{width:320px;height:380px;background:#ECE8DF;border-radius:14px;padding:26px 28px;color:#1B1B1F;box-shadow:0 26px 50px rgba(0,0,0,.5)}}
.dc-t{{font:900 56px Inter;margin-bottom:12px;letter-spacing:.02em}}
.vsb{{width:112px;height:112px;border-radius:50%;background:{CY};color:#0B0830;box-shadow:0 0 0 8px #0B0830,0 10px 30px rgba(0,0,0,.5);z-index:4}}
.vsb span{{position:absolute;left:0;top:0;width:112px;text-align:center;font:900 44px/112px Inter}}
.vsb .eq{{font-size:72px}}
.sg{{width:300px;font:900 52px/1.05 Inter;color:#2E9E5B;border:8px solid #2E9E5B;border-radius:16px;padding:10px 0;background:rgba(236,232,223,.96);text-align:center;z-index:5}}
.stk{{width:200px;padding:14px 16px;font:900 28px Inter;color:#1B1B1F;background:#FFD9D6;border-left:9px solid #E5484D;border-radius:6px;box-shadow:0 12px 20px rgba(0,0,0,.4)}}
.il{{font:italic 600 22px Inter;color:#8E88C8}}
.nd{{width:140px;height:140px;border-radius:50%;background:#ECE8DF;color:#1B1B1F;font:900 27px/140px Inter;text-align:center;box-shadow:0 14px 26px rgba(0,0,0,.45)}}
.penc{{width:520px;height:110px;background:#ECE8DF;color:#1B1B1F;border-radius:16px;text-align:center;font:900 62px/110px Inter;letter-spacing:.03em;box-shadow:0 20px 40px rgba(0,0,0,.45)}}
.ndok{{width:56px;height:56px;border-radius:50%;background:#45B26B;color:#fff;font:900 36px/56px Inter;text-align:center}}
.ndx{{width:56px;height:56px;border-radius:50%;background:#E5484D;color:#fff;font:900 36px/56px Inter;text-align:center}}
.aturan{{background:#ECE8DF;color:#1B1B1F;border-radius:20px;box-shadow:0 30px 60px rgba(0,0,0,.55);overflow:hidden}}
.at-h{{background:#1B1B1F;color:#ECE8DF;font:900 40px Inter;letter-spacing:.1em;padding:26px 40px}}
.at-n{{font:900 196px/1 Inter;text-align:center;padding:34px 0 6px;color:#1B1B1F}}
.at-l{{font:800 26px Inter;letter-spacing:.2em;color:#6A6A72;text-align:center;margin-top:4px}}
.at-r{{display:flex;justify-content:center;gap:14px;padding:22px 20px 38px;flex-wrap:nowrap}}
.atc{{font:900 28px Inter;border:4px solid #1B1B1F;padding:10px 16px;border-radius:10px;white-space:nowrap}}
.klip{{background:#ECE8DF;color:#1B1B1F;border-radius:16px;box-shadow:0 26px 50px rgba(0,0,0,.55)}}
.kl-h{{background:#1B1B1F;color:#ECE8DF;font:900 38px Inter;letter-spacing:.06em;padding:26px 36px;border-radius:16px 16px 0 0}}
.kl-r{{display:flex;align-items:center;justify-content:space-between;height:190px;padding:0 40px;border-bottom:3px dashed #C9C5BC;font:900 46px Inter}}
.kl-b{{width:76px;height:76px;border:6px solid #1B1B1F;border-radius:14px;position:relative}}
.kl-c{{position:absolute;left:-6px;top:-6px;width:76px;height:76px;border-radius:14px;background:#45B26B;padding:10px}}
.kl-c .chk path{{stroke:#fff}}
.hps{{background:#ECE8DF;color:#1B1B1F;border-radius:16px;box-shadow:0 26px 50px rgba(0,0,0,.55);overflow:hidden}}
.hp-h{{background:#1B1B1F;color:#ECE8DF;font:900 44px Inter;letter-spacing:.08em;padding:22px 34px}}
.hp-r{{height:128px;display:flex;align-items:center;justify-content:space-between;padding:0 34px;border-bottom:2px dashed #C9C5BC;font:900 32px Inter}}
.hp-r i{{display:block;height:16px;width:300px;background:#C9C5BC;border-radius:8px}}
.hp-r em{{font-style:normal;font:700 26px Inter;color:#8C8C94}}
.hp-r.bad{{background:rgba(229,72,77,.16);color:#B3262B}}
.tg{{font:900 26px Inter;color:#0B0830;background:{CY};padding:10px 20px;border-radius:30px;box-shadow:0 10px 20px rgba(0,0,0,.4)}}
.bersih{{font:900 44px Inter;color:#2E9E5B;border:7px solid #2E9E5B;border-radius:14px;padding:10px 28px;background:rgba(236,232,223,.96);z-index:5}}
.ukp{{background:#161047;border:5px solid #ECECEF;border-radius:16px}}
.ukp-h{{font:900 34px Inter;letter-spacing:.12em;text-align:center;padding:18px 0;border-bottom:3px solid #ECECEF;color:#ECECEF}}
.kirim{{width:320px;text-align:center;font:900 44px Inter;letter-spacing:.08em;background:{CY};color:#0B0830;padding:22px 0;border-radius:16px}}
.cat{{font:900 52px Inter;color:#E5484D;border:8px solid #E5484D;border-radius:14px;padding:6px 22px;background:rgba(236,232,223,.95);z-index:5}}
.fld{{width:400px;height:300px}}
.fld-tab{{width:160px;height:40px;background:#3AAFCB;border-radius:12px 12px 0 0}}
.fld-b{{height:260px;background:#5CD6F0;border-radius:0 16px 16px 16px;color:#0B0830;padding:30px;box-shadow:0 20px 36px rgba(0,0,0,.5)}}
.fld-b b{{display:block;font:900 52px Inter}}
.fld-b span{{font:800 28px Inter}}
.pap{{width:150px;height:190px;background:#ECE8DF;border-radius:8px;box-shadow:0 10px 20px rgba(0,0,0,.45);padding:16px}}
.pap .ln{{height:9px;margin:10px 0}}
.lbl2{{font:900 34px Inter;color:#0B0830;background:{CY};padding:10px 22px;border-radius:12px}}
.lbl2.r{{background:#E5484D;color:#fff}}
"""


class VideoPola2(Video):
    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self._n = -1
        self.css(CSS2)

    # ---------------------------------------------------------------- tokoh dengan tampilan sendiri
    def hero2(self, hid, x, s=1.0, flip=False, feet=L.FLOOR, shirt=None, pants=None, hair=None, skin=None):
        old = (L.SHIRT, L.PANTS, L.HAIR, L.SKIN)
        L.SHIRT, L.PANTS, L.HAIR, L.SKIN = shirt or L.SHIRT, pants or L.PANTS, hair or L.HAIR, skin or L.SKIN
        try:
            return self.hero(hid, x, s, flip, feet)
        finally:
            L.SHIRT, L.PANTS, L.HAIR, L.SKIN = old

    # ---------------------------------------------------------------- kerangka scene (transisi & kamera berbeda, tanpa penonton)
    def _scene(self, sid, inner, pill=None, drift=26, crowd=False):
        s, e = self.SPAN[sid]
        self._n += 1
        p = f'<div class="pill">{pill}</div>' if pill else ""
        self.BODY.append(f'<div id="{sid}" class="clip" data-start="{s}" data-duration="{round(e - s, 3)}" data-track-index="1">'
                         f'<div class="ent" id="{sid}-ent"><div class="cam" id="{sid}-cam">{inner}</div></div>{p}</div>')
        kinds = ["zoom", "up", "left", "zoom", "down", "right"]
        k = "none" if s == 0 else kinds[self._n % len(kinds)]
        ent = {"zoom": "scale:1.12,opacity:0", "up": "y:150,opacity:0", "down": "y:-150,opacity:0",
               "left": "x:-160,opacity:0", "right": "x:160,opacity:0"}.get(k)
        if ent:
            self.js(f'tl.fromTo("#{sid}-ent",{{{ent}}},{{scale:1,x:0,y:0,opacity:1,duration:.42,ease:"power3.out"}},{s});')
        if e < self.END:
            self.js(f'tl.to("#{sid}-ent",{{opacity:0,duration:.18}},{round(e - .18, 3)});')
        z0, z1 = (1.0, 1.05) if self._n % 2 == 0 else (1.05, 1.0)
        self.js(f'tl.fromTo("#{sid}-cam",{{scale:{z0}}},{{scale:{z1},duration:{round(e - s, 3)},ease:"none"}},{s});')
        if pill:
            self.js(f'tl.from("#{sid} .pill",{{x:-40,opacity:0,duration:.4,ease:"power3.out"}},{round(s + .1, 3)});')
        return s, e

    # ================================================================ SCENE BARU
    def dua_meja(self, sid, pill, t_vs, t_sama, t_lolos, t_catatan, doc="HPS", lab=("PPK A", "PPK B"),
                 stempel="LOLOS<br>REVIU", catatan=("revisi", "bukti?", "ganti")):
        """Hook: dua orang, satu dokumen sama. Hasil terbelah: A lolos (stempel hijau), B penuh catatan (sticky merah)."""
        ha, hb = f"{sid}ha", f"{sid}hb"

        def lane(k, y0, col, lbl, hid, look):
            return (f'<div class="abs lanebg" style="left:40px;top:{y0}px;width:1000px;height:520px"></div>'
                    f'<div class="abs lchip" style="left:72px;top:{y0 + 26}px;background:{col}">{lbl}</div>'
                    f'<div class="abs fl" style="left:70px;top:{y0 + 470}px;width:940px"></div>'
                    f'<div class="abs dcard" id="{sid}-d{k}" style="left:430px;top:{y0 + 80}px"><div class="dc-t">{doc}</div>{DOCL}{DOCL}</div>'
                    + self.hero2(hid, 96, .72, feet=y0 + 470, **look))

        stk = "".join(f'<div class="abs stk" id="{sid}-sk{i}" style="left:{780 + (i % 2) * 20}px;top:{980 + i * 120}px">{t}</div>' for i, t in enumerate(catatan))
        inner = (lane("a", 300, A_COL, lab[0], ha, A_LOOK) + lane("b", 900, B_COL, lab[1], hb, B_LOOK)
                 + f'<div class="abs vsb" id="{sid}-vs" style="left:484px;top:804px"><span id="{sid}-vst">VS</span><span class="eq" id="{sid}-vse">=</span></div>'
                 + f'<div class="abs sg" id="{sid}-sg" style="left:640px;top:430px">{stempel}</div>' + stk
                 + '<div class="abs il" style="left:72px;top:1440px">*ilustrasi</div>')
        s, e = self._scene(sid, inner, pill)
        self.js(f'tl.from("#{sid} .lanebg",{{opacity:0,y:50,stagger:.12,duration:.45,ease:"power3.out"}},{s + .05});')
        self.js(f'tl.from("#{sid} .lchip",{{scale:0,transformOrigin:"0% 50%",stagger:.1,duration:.3,ease:"back.out(2)"}},{s + .25});')
        self.js(f'tl.from("#{sid} .dcard",{{y:-70,rotation:-6,opacity:0,stagger:.1,duration:.45,ease:"back.out(1.5)"}},{s + .3});')
        self.js(f'tl.from("#{sid}-vs",{{scale:0,rotation:-90,duration:.4,ease:"back.out(2.2)"}},{t_vs});')
        self.js(f'tl.to("#{sid}-vst",{{opacity:0,duration:.15}},{t_sama});tl.fromTo("#{sid}-vse",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)"}},{t_sama});')
        self.js(f'tl.to(["#{sid}-da","#{sid}-db"],{{boxShadow:"0 0 0 9px {CY},0 26px 50px rgba(0,0,0,.5)",duration:.25}},{t_sama});')
        self.js(f'tl.to(["#{sid}-da","#{sid}-db"],{{boxShadow:"0 0 0 0px {CY},0 26px 50px rgba(0,0,0,.5)",duration:.2}},{t_lolos - .05});tl.to("#{sid}-vs",{{opacity:0,duration:.2}},{t_lolos - .05});')
        self.js(f'tl.fromTo("#{sid}-sg",{{scale:2.4,opacity:0,rotation:-16}},{{scale:1,opacity:1,rotation:-9,duration:.32,ease:"power4.in"}},{t_lolos});')
        self.arm(ha, "r", -160, t_lolos); self.arm(ha, "l", 160, t_lolos)
        rots = [-5, 4, -3]
        for i in range(len(catatan)):
            self.js(f'tl.fromTo("#{sid}-sk{i}",{{scale:0,rotation:-25,opacity:0}},{{scale:1,rotation:{rots[i % 3]},opacity:1,duration:.3,ease:"back.out(2)"}},{round(t_catatan + .14 * i, 3)});')
        self.js(f'tl.to("#{sid}-db",{{boxShadow:"0 0 0 9px {RED},0 26px 50px rgba(0,0,0,.5)",duration:.25}},{t_catatan});')
        self.head(hb, -14, t_catatan); self.arm(hb, "r", 150, t_catatan + .1)

    def dua_jalur(self, sid, pill, t_peng, t_bukan, t_alur, t_cek, kata="PENGALAMAN", labels=("SUSUN", "CEK", "KIRIM"), lab=("PPK A", "PPK B")):
        """Bedanya bukan di X, tapi di langkah CEK: A melewati CEK, B melompatinya."""
        def lane(k, y0, col, lbl):
            nodes = "".join(f'<div class="abs nd" id="{sid}-n{k}{i}" style="left:{120 + i * 350}px;top:{y0 + 110}px">{lb}</div>' for i, lb in enumerate(labels))
            return (f'<div class="abs lanebg" id="{sid}-bg{k}" style="left:40px;top:{y0}px;width:1000px;height:360px"></div>'
                    f'<div class="abs lchip" id="{sid}-lc{k}" style="left:72px;top:{y0 + 24}px;background:{col}">{lbl}</div>' + nodes)

        def svg(y0, arc):
            p = [f'<path id="{sid}-ln{{k}}{i}" d="M{260 + i * 350} 180 H{470 + i * 350 - (0 if i < 1 else 0)}" stroke="{LINE}" stroke-width="6" fill="none" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>' for i in range(2)]
            if arc:
                p.append(f'<path id="{sid}-arc" d="M215 112 Q540 -50 865 112" stroke="{RED}" stroke-width="8" fill="none" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>'
                         f'<path id="{sid}-arh" d="M838 84 L868 116 L826 120" stroke="{RED}" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity="0"/>')
            return f'<svg class="abs" style="left:0;top:{y0}px;width:1080px;height:360px;overflow:visible" viewBox="0 0 1080 360">{"".join(p)}</svg>'

        ya, yb = 520, 930
        inner = (f'<div class="abs penc" id="{sid}-pc" style="left:280px;top:350px">{kata}</div>'
                 f'<svg class="abs" id="{sid}-st" style="left:260px;top:350px;width:560px;height:110px" viewBox="0 0 560 110"><path d="M20 82 L540 28" stroke="{RED}" stroke-width="14" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg>'
                 + lane("a", ya, A_COL, lab[0]) + svg(ya, False).replace("{k}", "a")
                 + lane("b", yb, B_COL, lab[1]) + svg(yb, True).replace("{k}", "b")
                 + f'<div class="abs ndok" id="{sid}-ok" style="left:{120 + 350 + 96}px;top:{ya + 96}px">✓</div>'
                 + f'<div class="abs ndx" id="{sid}-no" style="left:{120 + 350 + 96}px;top:{yb + 96}px">✕</div>')
        s, e = self._scene(sid, inner, pill)
        self.js(f'tl.from("#{sid}-pc",{{y:-60,opacity:0,scale:.8,duration:.4,ease:"back.out(1.6)"}},{t_peng});')
        self.js(f'tl.to("#{sid}-st path",{{strokeDashoffset:0,duration:.3,ease:"power2.out"}},{t_bukan});')
        self.js(f'tl.to(["#{sid}-pc","#{sid}-st"],{{opacity:0,y:-30,duration:.25}},{t_alur - .05});')
        self.js(f'tl.from(["#{sid}-bga","#{sid}-bgb"],{{opacity:0,y:60,stagger:.15,duration:.45,ease:"power3.out"}},{t_alur});')
        self.js(f'tl.from(["#{sid}-lca","#{sid}-lcb"],{{scale:0,transformOrigin:"0% 50%",stagger:.15,duration:.3,ease:"back.out(2)"}},{t_alur + .2});')
        for k in "ab":
            self.js(f'tl.from("#{sid} [id^={sid}-n{k}]",{{scale:0,opacity:0,stagger:.12,duration:.32,ease:"back.out(2)"}},{t_alur + .25});')
        self.js(f'tl.to(["#{sid}-lna0","#{sid}-lnb0"],{{strokeDashoffset:0,duration:.35}},{t_alur + .7});')
        self.js(f'tl.to("#{sid}-lna1",{{strokeDashoffset:0,duration:.35}},{t_cek + .25});')
        self.js(f'tl.to("#{sid}-na1",{{backgroundColor:"{CY}",scale:1.12,duration:.25,ease:"back.out(2)"}},{t_cek});tl.from("#{sid}-ok",{{scale:0,duration:.3,ease:"back.out(2.5)"}},{t_cek + .1});')
        self.js(f'tl.to("#{sid}-arc",{{strokeDashoffset:0,duration:.45,ease:"power2.inOut"}},{t_cek + .05});tl.to("#{sid}-arh",{{opacity:1,duration:.1}},{t_cek + .45});')
        self.js(f'tl.to("#{sid}-nb1",{{opacity:.3,duration:.25}},{t_cek + .2});tl.from("#{sid}-no",{{scale:0,duration:.3,ease:"back.out(2.5)"}},{t_cek + .35});')

    def kartu_aturan(self, sid, pill, t_card, t_no, t_chips, judul="PERATURAN LKPP", nomor="3/2026", label="ALUR REVIU",
                     chips=("SPESIFIKASI", "HPS", "RANCANGAN KONTRAK")):
        h = f"{sid}h"
        cs = "".join(f'<span class="atc" id="{sid}-c{i}">{c}</span>' for i, c in enumerate(chips))
        inner = (f'<div class="abs aturan" id="{sid}-k" style="left:100px;top:340px;width:880px"><div class="at-h">{judul}</div><div class="at-n" id="{sid}-no">{nomor}</div>'
                 f'<div class="at-l">{label}</div><div class="at-r">{cs}</div></div>'
                 f'<div class="abs fl" style="left:70px;top:1400px;width:940px"></div>' + spot(800, 1200, 330)
                 + self.hero2(h, 720, .8, feet=1400, **A_LOOK))
        s, e = self._scene(sid, inner, pill)
        self.js(f'tl.from("#{sid}-k",{{y:-260,opacity:0,rotation:-4,duration:.5,ease:"back.out(1.3)"}},{t_card});')
        self.js(f'tl.from("#{sid}-no",{{scale:1.6,opacity:0,duration:.35,ease:"power3.out"}},{t_no});')
        self.js(f'tl.from("#{sid} .atc",{{y:20,opacity:0,stagger:.22,duration:.3,ease:"power2.out"}},{t_chips});')
        self.arm(h, "l", 120, t_card)

    def ceklis_klip(self, sid, pill, judul, rows, hero_left=True, look=A_LOOK, shift=0):
        """rows: [(label, t_centang)]. Papan klip dengan centang hijau per baris."""
        h = f"{sid}h"
        n = len(rows)
        rr = "".join(f'<div class="kl-r" id="{sid}-r{i}"><span>{lb}</span><div class="kl-b"><div class="kl-c" id="{sid}-c{i}">{L.CHECK}</div></div></div>' for i, (lb, t) in enumerate(rows))
        x = 70 + shift if not hero_left else 330 + shift
        hx = 60 if hero_left else 780
        inner = (f'<div class="abs klip" id="{sid}-k" style="left:{x}px;top:430px;width:680px"><div class="kl-h">{judul}</div>{rr}</div>'
                 f'<div class="abs fl" style="left:70px;top:1330px;width:940px"></div>' + spot(hx + 100, 1100, 330)
                 + self.hero2(h, hx, .92, feet=1330, **look))
        s, e = self._scene(sid, inner, pill)
        self.js(f'tl.from("#{sid}-k",{{x:{-120 if not hero_left else 120},opacity:0,duration:.45,ease:"power3.out"}},{s + .08});')
        self.js(f'tl.from("#{sid} .kl-r",{{opacity:0,x:-30,stagger:.12,duration:.3}},{s + .3});')
        for i, (lb, t) in enumerate(rows):
            self.js(f'tl.from("#{sid}-c{i}",{{scale:0,opacity:0,duration:.28,ease:"back.out(2.5)"}},{t});')
        self.arm(h, "r" if hero_left else "l", -125 if hero_left else 120, s + .3)
        self.arm(h, "l" if hero_left else "r", 150 if hero_left else -150, rows[-1][1])

    def lembar_hps(self, sid, pill, t_biaya, t_keluar, t_bukti, rows_bad=("BIAYA TAK TERDUGA", "LAIN-LAIN", "PPh"),
                   tags=("TANGGAL", "PEMBANDING", "SUMBER"), bersih="HPS BERSIH"):
        """Lembar HPS: tiga baris terlarang disorot merah lalu keluar; tiap harga ditempeli bukti."""
        h = f"{sid}h"
        good = "".join(f'<div class="hp-r" id="{sid}-g{i}"><i></i><em>Rp ▬▬▬</em></div>' for i in range(2))
        bad = "".join(f'<div class="hp-r bad" id="{sid}-b{i}"><span>{t}</span><em>Rp ▬▬▬</em></div>' for i, t in enumerate(rows_bad))
        tg = "".join(f'<div class="abs tg" style="left:640px;top:{470 + i * 125}px">{t}</div>' for i, t in enumerate(tags))
        inner = (f'<div class="abs hps" id="{sid}-sh" style="left:80px;top:350px;width:640px"><div class="hp-h">HPS</div>{good}{bad}</div>'
                 f'<div class="abs bersih" id="{sid}-bs" style="left:130px;top:760px">{bersih}</div>' + tg
                 + f'<div class="abs fl" style="left:70px;top:1330px;width:940px"></div>' + spot(870, 1100, 330)
                 + self.hero2(h, 790, .78, feet=1330, **A_LOOK))
        s, e = self._scene(sid, inner, pill)
        self.js(f'tl.from("#{sid}-sh",{{y:60,opacity:0,duration:.45,ease:"power3.out"}},{s + .05});')
        self.js(f'tl.to("#{sid} .hp-r.bad",{{x:14,duration:.07,repeat:5,yoyo:true}},{t_biaya});')
        for i in range(len(rows_bad)):
            self.js(f'tl.to("#{sid}-b{i}",{{x:760,rotation:{8 + i * 4},opacity:0,duration:.45,ease:"power2.in"}},{round(t_keluar + i * .13, 3)});')
        self.js(f'tl.from("#{sid}-bs",{{scale:2,opacity:0,rotation:-12,duration:.35,ease:"power4.in"}},{t_keluar + .55});')
        self.js(f'tl.from("#{sid} .tg",{{x:80,opacity:0,stagger:.2,duration:.3,ease:"back.out(1.8)"}},{t_bukti});')
        self.arm(h, "l", 120, s + .2)
        self.arm(h, "r", -150, t_keluar + .6)

    def dokumen_kembali(self, sid, pill, t_langsung, t_kirim, t_ukpbj, t_balik, t_biaya, t_catatan, tujuan="UKPBJ", tombol="KIRIM",
                        baris="BIAYA TAK TERDUGA", cap="CATATAN"):
        """PPK B langsung kirim; dokumen kembali dengan baris terlarang dilingkari merah."""
        h = f"{sid}h"
        inner = (f'<div class="abs dcard" id="{sid}-d" style="left:300px;top:380px;height:auto"><div class="dc-t">HPS</div>{DOCL}'
                 f'<div class="hp-r bad" id="{sid}-bad" style="height:64px;padding:0 10px;margin:6px -10px;font-size:25px;border:none"><span>{baris}</span></div>{DOCL}</div>'
                 f'<svg class="abs" style="left:270px;top:581px;width:380px;height:130px;overflow:visible" viewBox="0 0 380 130"><ellipse id="{sid}-ov" cx="190" cy="62" rx="178" ry="48" fill="none" stroke="{RED}" stroke-width="8" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" transform="rotate(-3 190 62)"/></svg>'
                 f'<div class="abs ukp" id="{sid}-u" style="left:720px;top:380px;width:300px;height:330px"><div class="ukp-h">{tujuan}</div></div>'
                 f'<div class="abs kirim" id="{sid}-bt" style="left:300px;top:880px">{tombol}</div>'
                 f'<div class="abs cat" id="{sid}-cat" style="left:520px;top:700px">{cap}</div>'
                 f'<div class="abs fl" style="left:70px;top:1330px;width:940px"></div>' + spot(180, 1100, 300)
                 + self.hero2(h, 50, .78, feet=1330, **B_LOOK))
        s, e = self._scene(sid, inner, pill)
        self.js(f'tl.from(["#{sid}-d","#{sid}-u"],{{y:60,opacity:0,stagger:.1,duration:.45,ease:"power3.out"}},{s + .05});tl.from("#{sid}-bt",{{scale:.6,opacity:0,duration:.35,ease:"back.out(2)"}},{s + .3});')
        self.arm(h, "r", -90, t_langsung)
        self.js(f'tl.to("#{sid}-bt",{{scale:.92,duration:.1,yoyo:true,repeat:1}},{t_kirim - .05});')
        self.js(f'tl.to("#{sid}-d",{{x:540,scale:.7,duration:.5,ease:"power2.in"}},{t_kirim});tl.to("#{sid}-d",{{opacity:0,duration:.1}},{t_kirim + .5});')
        self.js(f'tl.to("#{sid}-u",{{boxShadow:"0 0 0 9px {CY}",duration:.2,yoyo:true,repeat:1}},{t_ukpbj});')
        self.js(f'tl.fromTo("#{sid}-d",{{x:540,scale:.7,opacity:0}},{{x:0,scale:1,opacity:1,rotation:-4,duration:.5,ease:"back.out(1.6)",immediateRender:false}},{t_balik});')
        self.js(f'tl.to("#{sid}-ov",{{strokeDashoffset:0,duration:.45,ease:"power2.out"}},{t_biaya});')
        self.js(f'tl.fromTo("#{sid}-cat",{{scale:2.4,opacity:0,rotation:-14}},{{scale:1,opacity:1,rotation:-8,duration:.32,ease:"power4.in"}},{t_catatan});')
        self.head(h, -12, t_catatan)

    def dua_pencarian(self, sid, pill, t_buka, t_cari, lab=("PPK A", "PPK B"), judul="BUKTI HPS", sub_a="SATU FOLDER", sub_b="SATU PER SATU"):
        """A membuka satu folder (semua ada, centang hijau); B mencari satu per satu dengan kaca pembesar."""
        ha, hb = f"{sid}ha", f"{sid}hb"
        ya, yb = 330, 930
        docs_a = "".join(f'<div class="abs pap" id="{sid}-pa{i}" style="left:{520 + i * 150}px;top:{ya + 150}px"><div class="ln"></div><div class="ln s"></div><div class="ln"></div>'
                         f'<div class="ok5" style="position:absolute;right:10px;bottom:10px;width:46px;height:46px;font-size:30px;line-height:46px">✓</div></div>' for i in range(3))
        pos = [(420, 120, -12), (540, 250, 9), (660, 110, 6), (770, 250, -8), (330, 250, 5), (850, 130, -14), (640, 270, 11)]
        scat = "".join(f'<div class="abs pap" id="{sid}-pb{i}" style="left:{x}px;top:{yb + y}px;transform:rotate({r}deg)"><div class="ln"></div><div class="ln s"></div></div>' for i, (x, y, r) in enumerate(pos))
        mag = (f'<svg class="abs" id="{sid}-mg" style="left:380px;top:{yb + 100}px;width:120px;height:120px;z-index:6" viewBox="0 0 120 120"><circle cx="48" cy="48" r="36" fill="rgba(82,214,255,.18)" stroke="{LINE}" stroke-width="8"/>'
               f'<path d="M74 74 L108 108" stroke="{LINE}" stroke-width="12" stroke-linecap="round"/></svg>')
        inner = (f'<div class="abs lanebg" style="left:40px;top:{ya}px;width:1000px;height:520px"></div><div class="abs lchip" style="left:72px;top:{ya + 26}px;background:{A_COL}">{lab[0]}</div>'
                 f'<div class="abs lanebg" style="left:40px;top:{yb}px;width:1000px;height:520px"></div><div class="abs lchip" style="left:72px;top:{yb + 26}px;background:{B_COL}">{lab[1]}</div>'
                 f'<div class="abs fl" style="left:70px;top:{ya + 470}px;width:940px"></div><div class="abs fl" style="left:70px;top:{yb + 470}px;width:940px"></div>'
                 + docs_a
                 + f'<div class="abs fld" id="{sid}-fd" style="left:280px;top:{ya + 160}px"><div class="fld-tab"></div><div class="fld-b"><b>{judul}</b><span>lengkap</span></div></div>'
                 + scat + mag
                 + f'<div class="abs lbl2" id="{sid}-la" style="left:680px;top:{ya + 30}px">{sub_a}</div><div class="abs lbl2 r" id="{sid}-lb" style="left:640px;top:{yb + 30}px">{sub_b}</div>'
                 + self.hero2(ha, 70, .62, feet=ya + 470, **A_LOOK) + self.hero2(hb, 70, .62, feet=yb + 470, **B_LOOK))
        s, e = self._scene(sid, inner, pill)
        self.js(f'tl.from("#{sid} .lanebg",{{opacity:0,y:50,stagger:.12,duration:.45,ease:"power3.out"}},{s + .05});')
        self.js(f'tl.from("#{sid}-fd",{{y:-60,opacity:0,duration:.4,ease:"back.out(1.5)"}},{s + .2});')
        self.js(f'tl.from("#{sid} [id^={sid}-pb]",{{opacity:0,scale:.4,stagger:.06,duration:.3}},{s + .3});')
        self.js(f'tl.set("#{sid}-mg",{{opacity:0}},{s});')
        for i in range(3):
            self.js(f'tl.fromTo("#{sid}-pa{i}",{{opacity:0,y:60}},{{opacity:1,y:-60,duration:.35,ease:"back.out(1.6)"}},{round(t_buka + .1 + i * .12, 3)});')
        self.js(f'tl.from("#{sid}-la",{{scale:0,opacity:0,duration:.3,ease:"back.out(2)"}},{t_buka + .5});')
        self.arm(ha, "r", -150, t_buka + .5); self.arm(ha, "l", 150, t_buka + .5)
        pts = [(0, 0), (130, 120), (240, 0), (340, 120), (-90, 130), (420, 20)]
        self.js(f'tl.to("#{sid}-mg",{{opacity:1,duration:.15}},{t_cari});')
        for j, (dx, dy) in enumerate(pts):
            self.js(f'tl.to("#{sid}-mg",{{x:{dx},y:{dy},duration:.42,ease:"power2.inOut"}},{round(t_cari + .15 + j * .5, 3)});')
        self.js(f'tl.from("#{sid}-lb",{{scale:0,opacity:0,duration:.3,ease:"back.out(2)"}},{t_cari + .2});')
        self.head(hb, -10, t_cari); self.head(hb, 10, t_cari + .8); self.head(hb, -10, t_cari + 1.6)

    # ---------------------------------------------------------------- build: terapkan tema warna
    def build(self, key=(), cover=None):
        super().build(key=key, cover=cover)
        p = f"{self.out}/index.html"
        html = open(p).read()
        for a, b in THEME.items():
            html = html.replace(a, b)
        open(p, "w").write(html)
