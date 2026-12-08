"""stickman_lib.py — pustaka video ads gaya "Stickman Gelap" (1080x1920, HTML + GSAP untuk Hyperframes).

Pemakaian ringkas (lihat contoh lengkap di contoh_lengkap.py):
    from stickman_lib import Video, YEL, RED
    v = Video("work/words.json", "work/voice.wav", "proj_x", tag="PP 16/2026")
    at = v.at
    v.potong(s1=0, s2=at("APB", 2), s3=at("Ada"), ...)      # urutan = urutan scene
    v.hook_stempel("s1", "PERDES APB DESA", ...)            # satu fungsi = satu scene
    ...
    v.build(key=["Tahan", "Klik"], cover=at("lima") + 1.5)

Semua waktu (t_*) dalam detik, biasanya dari v.at("kata", n). Parameter waktu yang None diisi otomatis
relatif ke awal scene. Teks boleh berisi HTML sederhana (<br>, <b>, &amp;).
"""
import json, os, random, re, shutil

SKIN, HAIR, SHIRT, PANTS = "#E2B48C", "#17171B", "#222B3D", "#2B303B"
PAPER, LINE, MUTE = "#ECE8DF", "#E9E9EC", "#8C8C94"
YEL, GRN, RED = "#F5B820", "#45B26B", "#E5484D"
FLOOR = 1135
CHECK = '<svg viewBox="0 0 40 40" class="chk"><path d="M7 21 L16 30 L33 10" fill="none" stroke="#1B1B1F" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CURSOR = '<svg viewBox="0 0 40 52"><path d="M3 3 L3 42 L13 33 L20 49 L27 46 L20 30 L34 30Z" fill="#F4F4F6" stroke="#111" stroke-width="3" stroke-linejoin="round"/></svg>'
DOCL = '<div class="ln"></div><div class="ln s"></div><div class="ln"></div>'
BULAN = ["JANUARI", "FEBRUARI", "MARET", "APRIL", "MEI", "JUNI", "JULI", "AGUSTUS", "SEPTEMBER", "OKTOBER", "NOVEMBER", "DESEMBER"]


def norm(t):
    return re.sub(r"[^\w]", "", t.lower())


def spot(x, y, r=520):
    return f'<div class="abs spot" style="left:{x - r}px;top:{y - r}px;width:{2 * r}px;height:{2 * r}px"></div>'


def crowd_rows(seed=3):
    """Penonton duduk membelakangi kamera (dekorasi bawah, y 1330+)."""
    rnd = random.Random(seed)
    out = []
    rows = [(1380, 46, 140, "#4A4A50", "#6E6E74"), (1520, 58, 160, "#55555B", "#7E7E85"), (1690, 72, 190, "#606066", "#8E8E95")]
    for y, r, gap, body, head in rows:
        x = -40 + rnd.randint(0, 50)
        while x < 1120:
            out.append(f'<path d="M{x - r * 1.5} {y + r * 3.4} Q{x - r * 1.45} {y + r * .9} {x} {y + r * .9} Q{x + r * 1.45} {y + r * .9} {x + r * 1.5} {y + r * 3.4}Z" fill="{body}"/>'
                       f'<circle cx="{x}" cy="{y}" r="{r}" fill="{head}"/>')
            x += gap + rnd.randint(-10, 10)
    return f'<svg class="abs crowd" style="left:0;top:0;width:1080px;height:1920px" viewBox="0 0 1080 1920">{"".join(out)}</svg>'


def lamp():
    return ('<div class="abs" style="left:539px;top:0;width:2px;height:236px;background:#3A3A40"></div>'
            '<svg class="abs" style="left:470px;top:230px;width:140px;height:44px" viewBox="0 0 140 44"><path d="M30 2 H110 L136 42 H4Z" fill="#141418" stroke="#55555C" stroke-width="2.5"/></svg>'
            '<div class="abs cone"></div>')


def clock(x, y):
    return (f'<svg class="abs" style="left:{x}px;top:{y}px;width:110px;height:110px" viewBox="0 0 110 110"><circle cx="55" cy="55" r="50" fill="#121216" stroke="#6A6A72" stroke-width="3"/>'
            '<line x1="55" y1="55" x2="55" y2="22" stroke="#DADADF" stroke-width="4" stroke-linecap="round"/><line x1="55" y1="55" x2="78" y2="62" stroke="#DADADF" stroke-width="3" stroke-linecap="round"/><circle cx="55" cy="55" r="4" fill="#DADADF"/></svg>')


class Video:
    def __init__(self, words_path, voice_path, out_dir, tag=""):
        self.W = json.load(open(words_path))
        self.END = round(self.W[-1]["end"] + 1.4, 2)
        self.out, self.tag = out_dir, tag
        self.JS, self.BODY, self.SPAN, self.extra_css = [], [], {}, []
        os.makedirs(f"{out_dir}/assets", exist_ok=True)
        shutil.copy(voice_path, f"{out_dir}/assets/voice.wav")

    # ------------------------------------------------------------ waktu
    def at(self, word, n=1):
        """Detik mulai kemunculan ke-n dari kata (tanda baca & huruf besar diabaikan)."""
        hits = [w for w in self.W if norm(w["word"]) == norm(word)]
        if len(hits) < n:
            raise ValueError(f"kata '{word}' ke-{n} tidak ada (ditemukan {len(hits)}x)")
        return round(hits[n - 1]["start"], 3)

    def potong(self, **cuts):
        """Titik potong scene: potong(s1=0, s2=at('Pertama'), ...). Scene terakhir berlanjut sampai akhir."""
        ids = list(cuts)
        for i, k in enumerate(ids):
            e = cuts[ids[i + 1]] if i + 1 < len(ids) else self.END
            self.SPAN[k] = (round(cuts[k], 3), round(e, 3))
        return self.SPAN

    def js(self, s):
        self.JS.append(s)

    def css(self, s):
        self.extra_css.append(s)

    # ------------------------------------------------------------ tokoh
    def hero(self, hid, x, s=1.0, flip=False, feet=FLOOR):
        """Tokoh utama berwarna. Lengan: arm(hid,'r',-70)=menunjuk kanan, -120 kanan atas, -160 atas; 'l' kebalikannya."""
        w, h = 200 * s, 420 * s
        fl = ' transform="translate(200,0) scale(-1,1)"' if flip else ""
        self.js(f'gsap.set("#{hid}-al",{{svgOrigin:"68 126"}});gsap.set("#{hid}-ar",{{svgOrigin:"132 126"}});'
                f'gsap.set("#{hid}-ll",{{svgOrigin:"88 245"}});gsap.set("#{hid}-lr",{{svgOrigin:"112 245"}});gsap.set("#{hid}-hd",{{svgOrigin:"100 100"}});')
        return f'''<svg id="{hid}" class="abs" style="left:{x}px;top:{feet - h}px;width:{w}px;height:{h}px;overflow:visible" viewBox="0 0 200 420"><g{fl}>
<g id="{hid}-ll"><line x1="88" y1="245" x2="84" y2="398" stroke="{PANTS}" stroke-width="16" stroke-linecap="round"/><ellipse cx="78" cy="404" rx="19" ry="8" fill="#101115"/></g>
<g id="{hid}-lr"><line x1="112" y1="245" x2="116" y2="398" stroke="{PANTS}" stroke-width="16" stroke-linecap="round"/><ellipse cx="122" cy="404" rx="19" ry="8" fill="#101115"/></g>
<g id="{hid}-al"><line x1="68" y1="126" x2="52" y2="232" stroke="{SHIRT}" stroke-width="15" stroke-linecap="round"/><circle cx="51" cy="241" r="10" fill="{SKIN}"/></g>
<rect x="92" y="94" width="16" height="22" fill="{SKIN}"/>
<rect x="60" y="110" width="80" height="145" rx="30" fill="{SHIRT}"/>
<path d="M84 111 L100 134 L116 111" fill="none" stroke="{PAPER}" stroke-width="5" stroke-linejoin="round"/>
<line x1="94" y1="120" x2="101" y2="168" stroke="{PAPER}" stroke-width="2" opacity=".55"/><rect x="90" y="166" width="22" height="28" rx="4" fill="{PAPER}"/><rect x="94" y="172" width="14" height="4" fill="{SHIRT}"/>
<g id="{hid}-ar"><line x1="132" y1="126" x2="148" y2="232" stroke="{SHIRT}" stroke-width="15" stroke-linecap="round"/><circle cx="149" cy="241" r="10" fill="{SKIN}"/></g>
<g id="{hid}-hd"><circle cx="100" cy="60" r="40" fill="{SKIN}"/>
<path d="M59 62 Q57 16 101 16 Q145 16 141 60 Q132 38 108 40 Q90 42 78 32 Q70 46 59 62Z" fill="{HAIR}"/>
<rect x="76" y="56" width="20" height="15" rx="4" fill="none" stroke="{HAIR}" stroke-width="3"/><rect x="104" y="56" width="20" height="15" rx="4" fill="none" stroke="{HAIR}" stroke-width="3"/><line x1="96" y1="62" x2="104" y2="62" stroke="{HAIR}" stroke-width="3"/>
<circle cx="87" cy="64" r="2.6" fill="{HAIR}"/><circle cx="115" cy="64" r="2.6" fill="{HAIR}"/>
<path d="M91 84 Q100 89 109 84" fill="none" stroke="#8A5A3C" stroke-width="3" stroke-linecap="round"/></g>
</g></svg>'''

    def arm(self, hid, side, rot, t, d=.45):
        self.js(f'tl.to("#{hid}-a{side}",{{rotation:{rot},duration:{d},ease:"back.out(1.6)"}},{round(t, 3)});')

    def head(self, hid, rot, t):
        self.js(f'tl.to("#{hid}-hd",{{rotation:{rot},duration:.3}},{round(t, 3)});')

    def walk(self, hid, t0, t1, speed=.32):
        n = int((t1 - t0) / speed)
        n -= n % 2
        if n < 2:
            return
        self.js(f'tl.fromTo("#{hid}-ll",{{rotation:-16}},{{rotation:16,duration:{speed},ease:"sine.inOut",repeat:{n - 1},yoyo:true,immediateRender:false}},{t0});')
        self.js(f'tl.fromTo("#{hid}-lr",{{rotation:16}},{{rotation:-16,duration:{speed},ease:"sine.inOut",repeat:{n - 1},yoyo:true,immediateRender:false}},{t0});')
        self.js(f'tl.to(["#{hid}-ll","#{hid}-lr"],{{rotation:0,duration:.2}},{round(t0 + n * speed, 3)});')

    def walker(self, wid, x, s=1.0, shade="#5E5E64", head="#A6A6AC", feet=FLOOR):
        w, h = 120 * s, 300 * s
        self.js(f'gsap.set("#{wid}-ll",{{svgOrigin:"52 186"}});gsap.set("#{wid}-lr",{{svgOrigin:"68 186"}});')
        return f'''<svg id="{wid}" class="abs" style="left:{x}px;top:{feet - h}px;width:{w}px;height:{h}px;overflow:visible" viewBox="0 0 120 300">
<g id="{wid}-ll"><line x1="52" y1="186" x2="48" y2="292" stroke="#3F3F45" stroke-width="12" stroke-linecap="round"/></g>
<g id="{wid}-lr"><line x1="68" y1="186" x2="72" y2="292" stroke="#3F3F45" stroke-width="12" stroke-linecap="round"/></g>
<rect x="34" y="76" width="52" height="118" rx="22" fill="{shade}"/>
<line x1="42" y1="98" x2="24" y2="150" stroke="{shade}" stroke-width="11" stroke-linecap="round"/><rect x="8" y="138" width="22" height="28" rx="2" fill="{PAPER}"/>
<circle cx="60" cy="42" r="32" fill="{head}"/><circle cx="44" cy="40" r="3" fill="#2A2A2E"/><circle cx="56" cy="40" r="3" fill="#2A2A2E"/><line x1="44" y1="56" x2="54" y2="56" stroke="#2A2A2E" stroke-width="2.5" stroke-linecap="round"/>
</svg>'''

    # ------------------------------------------------------------ kerangka scene
    def _scene(self, sid, inner, pill=None, drift=26, crowd=True):
        s, e = self.SPAN[sid]
        p = f'<div class="pill">{pill}</div>' if pill else ""
        if crowd:
            inner += crowd_rows(sum(map(ord, sid)) % 97)
        self.BODY.append(f'<div id="{sid}" class="clip" data-start="{s}" data-duration="{round(e - s, 3)}" data-track-index="1">'
                         f'<div class="ent" id="{sid}-ent"><div class="cam" id="{sid}-cam">{inner}</div></div>{p}</div>')
        self.js(f'tl.fromTo("#{sid}-ent",{{x:{0 if s == 0 else 150},opacity:{1 if s == 0 else 0}}},{{x:0,opacity:1,duration:.45,ease:"power3.out"}},{s});')
        if e < self.END:
            self.js(f'tl.to("#{sid}-ent",{{x:-150,opacity:0,duration:.28,ease:"power2.in"}},{round(e - .28, 3)});')
        self.js(f'tl.fromTo("#{sid}-cam",{{x:{drift}}},{{x:{-drift},duration:{round(e - s, 3)},ease:"none"}},{s});')
        if pill:
            self.js(f'tl.from("#{sid} .pill",{{y:-30,opacity:0,duration:.4,ease:"power3.out"}},{round(s + .1, 3)});')
        return s, e

    def _t(self, sid, t, off):
        return round(t if t is not None else self.SPAN[sid][0] + off, 3)

    # ============================================================ KATALOG SCENE
    # ---- 1. Hook: dokumen di meja + stempel turun lalu ditahan
    def hook_stempel(self, sid, pill, kicker, judul, label_ttd, t_turun, t_tahan, cap="TAHAN DULU"):
        h = f"{sid}h"
        inner = (f'<svg class="abs" style="left:60px;top:990px;width:780px;height:150px" viewBox="0 0 780 150"><path d="M4 6 H776" stroke="{LINE}" stroke-width="5"/>'
                 f'<path d="M60 6 V145 M720 6 V145" stroke="{LINE}" stroke-width="4"/></svg>'
                 f'<div class="abs perdes" id="{sid}-pd"><div class="pd-k">{kicker}</div><div class="pd-t">{judul}</div>{DOCL}{DOCL}<div class="pd-sig">{label_ttd}</div></div>'
                 f'<svg class="abs" id="{sid}-stp" style="left:330px;top:300px;width:240px;height:330px" viewBox="0 0 240 330">'
                 f'<circle cx="120" cy="50" r="44" fill="#1B1B1F" stroke="{LINE}" stroke-width="4"/><rect x="96" y="90" width="48" height="120" fill="#1B1B1F" stroke="{LINE}" stroke-width="4"/>'
                 f'<rect x="20" y="206" width="200" height="70" rx="8" fill="#1B1B1F" stroke="{LINE}" stroke-width="4"/><rect x="30" y="276" width="180" height="36" fill="{RED}" opacity=".85"/></svg>'
                 f'<div class="abs stamp" id="{sid}-cap" style="top:740px">{cap}</div>'
                 + spot(930, 880, 380) + self.hero(h, 830, .92))
        s, e = self._scene(sid, inner, pill)
        self.js(f'tl.from("#{sid}-pd",{{y:60,opacity:0,rotation:-8,duration:.45,ease:"power3.out"}},{s + .05});')
        self.js(f'tl.fromTo("#{sid}-stp",{{y:-420}},{{y:0,duration:1.1,ease:"power2.in"}},{t_turun});')
        self.js(f'tl.fromTo("#{sid}-stp",{{x:-5}},{{x:5,duration:.05,repeat:7,yoyo:true,immediateRender:false}},{t_tahan});')
        self.arm(h, "r", -70, t_tahan - .15, .3)
        self.js(f'tl.fromTo("#{sid}-cap",{{scale:2.4,opacity:0,rotation:-14}},{{scale:1,opacity:1,rotation:-9,duration:.32,ease:"power4.in"}},{t_tahan});')

    # ---- 2. Hook: monitor + form, kursor ke tombol lalu ditahan
    def hook_monitor(self, sid, pill, header, baris, tombol, t_kursor, t_tahan, cap="TAHAN DULU"):
        """baris: [("Masa Pajak", "Agustus 2026"), ...] maksimal 3."""
        h = f"{sid}h"
        rows = "".join(f'<div class="scr-r"><span>{k}</span><b>{v}</b></div>' for k, v in baris[:3])
        inner = (f'<svg class="abs" style="left:70px;top:360px;width:760px;height:780px" viewBox="0 0 760 780">'
                 f'<rect x="4" y="4" width="752" height="520" rx="22" fill="#111115" stroke="{LINE}" stroke-width="4"/>'
                 f'<rect x="330" y="524" width="100" height="160" fill="none" stroke="{LINE}" stroke-width="4"/><path d="M220 771 H540" stroke="{LINE}" stroke-width="4"/><path d="M330 684 L260 771 M430 684 L500 771" stroke="{LINE}" stroke-width="4"/></svg>'
                 f'<div class="abs scr" style="left:110px;top:400px;width:680px;height:440px"><div class="scr-h">{header}</div>{rows}'
                 f'<div class="btn" id="{sid}-b">{tombol}</div></div>'
                 f'<div class="abs cur" id="{sid}-cur">{CURSOR}</div>'
                 f'<div class="abs stamp" id="{sid}-cap">{cap}</div>'
                 + spot(930, 880, 380) + self.hero(h, 830, .92))
        s, e = self._scene(sid, inner, pill)
        self.js(f'tl.from("#{sid} .scr-r",{{opacity:0,x:-30,stagger:.08,duration:.3}},{s + .05});tl.from("#{sid}-b",{{scale:.6,opacity:0,duration:.35,ease:"back.out(2)"}},{s + .25});')
        self.js(f'tl.fromTo("#{sid}-cur",{{x:1150,y:1350}},{{x:560,y:770,duration:.9,ease:"power2.inOut"}},{t_kursor});')
        self.arm(h, "r", -70, t_tahan - .15, .3)
        self.js(f'tl.fromTo("#{sid}-cap",{{scale:2.4,opacity:0,rotation:-14}},{{scale:1,opacity:1,rotation:-9,duration:.32,ease:"power4.in"}},{t_tahan});')
        self.js(f'tl.to("#{sid}-b",{{background:"#3A3A40",color:"#8C8C94",duration:.2}},{t_tahan + .3});')

    # ---- 3. Kalender + (opsional) dokumen lama dicap, dokumen baru masuk
    def kalender(self, sid, pill, bulan, tahun, hari_mulai, tanggal, catatan, t_tanggal, t_catatan=None,
                 lama=None, baru=None, cap_lama="DICABUT", cap_baru="RUJUKAN BARU", t_lama=None, t_cap=None, t_baru=None, t_cap_baru=None):
        """bulan 1-12; hari_mulai = kolom tanggal 1 (0=Senin ... 6=Minggu); tanggal = yang dilingkari.
        lama: [("PP 43", "tahun 2014"), ...] maks 2; baru: ("PP 16", "tahun 2026")."""
        import calendar
        n = calendar.monthrange(tahun, bulan)[1]
        days = "".join(f'<span class="d1" id="{sid}-d">{d}</span>' if d == tanggal else f'<span>{d}</span>' for d in [""] * hari_mulai + list(range(1, n + 1)))
        inner = (f'<div class="abs cal" style="left:300px;top:320px;width:480px"><div class="pinb"></div><div class="cal-h">{BULAN[bulan - 1]} {tahun}</div>'
                 '<div class="cal-w"><span>S</span><span>S</span><span>R</span><span>K</span><span>J</span><span>S</span><span>M</span></div>'
                 f'<div class="cal-g">{days}</div><div class="cal-f" id="{sid}-f">{catatan}</div></div>')
        xs = [50, 330]
        for i, (jd, sb) in enumerate((lama or [])[:2]):
            inner += f'<div class="abs doc pp" id="{sid}-o{i}" style="left:{xs[i]}px;top:{800 + i * 10}px"><div class="doc-t">{jd}</div><div class="doc-s">{sb}</div>{DOCL}<div class="cab" id="{sid}-cb{i}">{cap_lama}</div></div>'
        if baru:
            inner += f'<div class="abs doc pp new" id="{sid}-nw" style="left:620px;top:790px"><div class="doc-t">{baru[0]}</div><div class="doc-s">{baru[1]}</div>{DOCL}<div class="tag12" id="{sid}-tg">{cap_baru}</div></div>'
        s, e = self._scene(sid, inner, pill)
        self.js(f'tl.from("#{sid} .cal",{{y:-120,opacity:0,duration:.5,ease:"back.out(1.4)"}},{s + .05});')
        self.js(f'tl.fromTo("#{sid}-d",{{boxShadow:"0 0 0 0px {YEL}"}},{{boxShadow:"0 0 0 6px {YEL}",duration:.3}},{t_tanggal});')
        self.js(f'tl.from("#{sid}-f",{{opacity:0,y:10,duration:.3}},{self._t(sid, t_catatan, .9)});')
        k = len((lama or [])[:2])
        if k:
            ids = ",".join(f'"#{sid}-o{i}"' for i in range(k))
            cbs = ",".join(f'"#{sid}-cb{i}"' for i in range(k))
            tc = self._t(sid, t_cap, 2.2)
            self.js(f'tl.from([{ids}],{{y:80,opacity:0,stagger:.12,duration:.4,ease:"power3.out"}},{self._t(sid, t_lama, 1.5)});')
            self.js(f'tl.from([{cbs}],{{scale:2,opacity:0,stagger:.1,duration:.28,ease:"power4.in"}},{tc});tl.to([{ids}],{{opacity:.35,duration:.3}},{tc + .3});')
        if baru:
            self.js(f'tl.from("#{sid}-nw",{{x:400,opacity:0,duration:.5,ease:"power3.out"}},{self._t(sid, t_baru, 2.8)});')
            self.js(f'tl.from("#{sid}-tg",{{scale:2,opacity:0,rotation:8,duration:.3,ease:"power4.in"}},{self._t(sid, t_cap_baru, 3.3)});')

    # ---- 4. Papan kelas 5 kertas (04 dicentang, 05 bertanda ?)
    def _notes(self, pref, labels):
        out = ""
        for i, lb in enumerate(labels[:5]):
            q = i == 4
            body = '<div class="q">?</div>' if q else DOCL
            rot = 6 if q else [-2, 1, -1, 2][i]
            out += (f'<div class="note abs{" q5" if q else ""}" id="{pref}{i + 1}" style="left:{104 + i * 146}px;top:470px;transform:rotate({rot}deg)"><div class="pin"></div>'
                    f'<div class="num">0{i + 1}</div>{body}<div class="nl">{lb}</div><div class="ck" id="{pref}{i + 1}-ck">{CHECK}</div></div>')
        return out

    def papan(self, sid, pill, judul, labels, footer, t_kertas, t_centang, t_sorot, t_goyang=None):
        """labels: 5 label pendek (maks ~13 huruf). Kertas 05 = poin yang sering kelewat."""
        h = f"{sid}h"
        board = (f'<div class="abs board" style="left:70px;top:340px;width:790px;height:470px"><div class="bt">{judul}</div>'
                 f'<div class="bf" id="{sid}-bf">{footer}</div></div>' + self._notes(f"{sid}n", labels))
        inner = lamp() + clock(900, 290) + board + spot(960, 860, 420) + self.hero(h, 860, .9)
        s, e = self._scene(sid, inner, pill, drift=18)
        self.js(f'tl.from("#{sid} .board",{{opacity:0,scale:.94,duration:.45}},{s + .05});')
        self.js(f'tl.from("#{sid} .note",{{y:-160,opacity:0,rotation:-25,stagger:.13,duration:.42,ease:"back.out(1.5)"}},{t_kertas});')
        self.arm(h, "l", 120, t_kertas - .1)
        ck = ",".join(f'"#{sid}n{i}-ck"' for i in range(1, 5))
        self.js(f'tl.from([{ck}],{{scale:0,opacity:0,stagger:.14,duration:.25,ease:"back.out(2.5)"}},{t_centang});')
        self.js(f'tl.from("#{sid}-bf",{{opacity:0,y:12,duration:.3}},{t_centang + .6});')
        self.js(f'tl.to("#{sid}n5",{{scale:1.18,boxShadow:"0 0 60px 8px rgba(245,184,32,.45)",duration:.35,ease:"back.out(2)"}},{t_sorot});')
        tg = t_goyang if t_goyang is not None else t_sorot + .6
        self.js(f'tl.fromTo("#{sid}n5 .q",{{rotation:-14}},{{rotation:14,duration:.18,repeat:5,yoyo:true,immediateRender:false}},{tg});')
        self.head(h, -8, tg)

    # ---- 5. Callback ke papan: kertas 05 maju ke tengah, teks besar kuning
    def papan_callback(self, sid, pill, judul, labels, teks_besar, t_maju=None, t_teks=None):
        h = f"{sid}h"
        inner = (lamp() + clock(900, 290) + f'<div class="abs board" style="left:70px;top:340px;width:790px;height:470px"><div class="bt">{judul}</div></div>'
                 + self._notes(f"{sid}m", labels) + f'<div class="abs big5" id="{sid}-big">{teks_besar}</div>' + spot(960, 860, 420) + self.hero(h, 860, .9))
        s, e = self._scene(sid, inner, pill, drift=14)
        self.arm(h, "l", 120, s + .1)
        tm, tt = self._t(sid, t_maju, .6), self._t(sid, t_teks, 1.4)
        others = ",".join(f'"#{sid}m{i}"' for i in range(1, 5))
        self.js(f'tl.to([{others}],{{opacity:.25,duration:.4}},{tm});')
        self.js(f'tl.to("#{sid}m5",{{x:-300,y:-40,scale:2.1,rotation:0,boxShadow:"0 0 80px 10px rgba(245,184,32,.4)",duration:.6,ease:"power3.inOut"}},{tm});')
        self.js(f'tl.to("#{sid}m5 .q",{{opacity:0,duration:.2}},{tt - .1});tl.from("#{sid}-big",{{opacity:0,y:30,duration:.35,ease:"back.out(1.6)"}},{tt});')

    # ---- 6. Pilih A atau B: dua pintu
    def dua_pintu(self, sid, pill, kiri, kanan, t_tanya, t_kiri, t_kanan, warna_kiri=RED, warna_kanan=YEL):
        """kiri/kanan: (judul_papan, chip). Judul boleh 2 baris pakai <br>."""
        h = f"{sid}h"

        def door(did, x, title, chip, col):
            return (f'<div class="abs sign" id="{did}-s" style="left:{x - 20}px;top:440px;width:340px">{title}</div>'
                    f'<svg class="abs" style="left:{x}px;top:560px;width:300px;height:575px" viewBox="0 0 300 575"><rect x="3" y="3" width="294" height="572" fill="#101014" stroke="{LINE}" stroke-width="4"/>'
                    f'<rect id="{did}-l" x="22" y="22" width="256" height="553" fill="{col}" opacity="0"/><circle cx="252" cy="300" r="9" fill="{LINE}"/></svg>'
                    f'<div class="abs chip2" id="{did}-c" style="left:{x + 40}px;top:600px;background:{col}">{chip}</div>')
        tl_ = kiri[0] if "<br>" in kiri[0] or "<br>" not in kanan[0] else "<br>" + kiri[0]
        tr_ = kanan[0] if "<br>" in kanan[0] or "<br>" not in kiri[0] else "<br>" + kanan[0]
        inner = (door(f"{sid}L", 110, tl_, kiri[1], warna_kiri) + door(f"{sid}R", 670, tr_, kanan[1], warna_kanan)
                 + spot(540, 950, 360) + self.hero(h, 440, .8) + f'<div class="abs bigq" id="{sid}-q">?</div>')
        s, e = self._scene(sid, inner, pill)
        self.js(f'tl.from("#{sid} .sign",{{y:-40,opacity:0,stagger:.12,duration:.4}},{s + .1});')
        self.js(f'tl.from("#{sid}-q",{{scale:0,opacity:0,duration:.35,ease:"back.out(2.5)"}},{t_tanya});')
        self.arm(h, "l", 95, t_kiri)
        self.js(f'tl.to("#{sid}L-l",{{opacity:.3,duration:.3}},{t_kiri});tl.from("#{sid}L-c",{{scale:2,opacity:0,duration:.28,ease:"power4.in"}},{t_kiri});')
        self.arm(h, "l", 0, t_kanan, .3)
        self.arm(h, "r", -95, t_kanan)
        self.js(f'tl.to("#{sid}L-l",{{opacity:.1,duration:.3}},{t_kanan});tl.to("#{sid}R-l",{{opacity:.3,duration:.3}},{t_kanan});'
                f'tl.to("#{sid}R-s",{{color:"{YEL}",duration:.2}},{t_kanan});tl.from("#{sid}R-c",{{scale:2,opacity:0,duration:.28,ease:"power4.in"}},{t_kanan});')

    # ---- 7. Batas / proporsi: bar dua porsi + garis batas
    def bar_proporsi(self, sid, pill, judul, pct_kiri, label_kiri, label_kanan, label_batas, teks_ok, t_batas, t_kanan, t_kiri, t_angka_kiri=None, t_angka_kanan=None):
        h = f"{sid}h"
        pk, pr = pct_kiri, 100 - pct_kiri
        inner = (f'<div class="abs bar7" style="left:90px;top:380px;width:900px"><div class="b7-t">{judul}</div>'
                 f'<div class="b7-bar"><div class="b7-a" id="{sid}-a" style="width:{pk}%"><b id="{sid}-na">{pk}%</b></div><div class="b7-b" id="{sid}-b" style="width:{pr}%"><b id="{sid}-nb">{pr}%</b></div>'
                 f'<div class="b7-m" id="{sid}-m" style="left:{pk}%"><span>{label_batas}</span></div></div>'
                 f'<div class="b7-l"><span>{label_kiri}</span><span>{label_kanan}</span></div>'
                 f'<div class="b7-ok" id="{sid}-ok">✓ {teks_ok}</div></div>' + spot(140, 1000, 300) + self.hero(h, 30, .62))
        s, e = self._scene(sid, inner, pill)
        tak = t_angka_kiri if t_angka_kiri is not None else t_kiri + .3
        tan = t_angka_kanan if t_angka_kanan is not None else t_kanan + .3
        self.js(f'tl.from("#{sid} .bar7",{{opacity:0,y:40,duration:.4}},{s + .05});tl.from("#{sid}-m",{{opacity:0,y:-30,duration:.3}},{t_batas});')
        self.js(f'tl.from("#{sid}-b",{{scaleX:0,transformOrigin:"0 50%",duration:.5,ease:"power3.out"}},{t_kanan - .1});')
        self.js(f'tl.from("#{sid}-a",{{scaleX:0,transformOrigin:"0 50%",duration:.5,ease:"power3.out"}},{t_kiri});')
        self.js(f'tl.from("#{sid}-na",{{opacity:0,scale:.4,duration:.25,ease:"back.out(2)"}},{tak});tl.from("#{sid}-nb",{{opacity:0,scale:.4,duration:.25,ease:"back.out(2)"}},{tan});')
        self.js(f'tl.from("#{sid}-ok",{{opacity:0,y:10,duration:.3}},{max(tak, tan) + .3});')
        self.arm(h, "r", -125, t_batas)

    # ---- 8. 3 kemungkinan hasil: jemuran kartu nilai
    def jemuran_hasil(self, sid, pill, items, subjudul=None, t_sub=None):
        """items: 3 x (judul, nilai_besar, keterangan, t). Mis. ("KURANG BAYAR", "+", "setor tambahan", at("Kurang"))."""
        h = f"{sid}h"
        cc = "".join(f'<div class="abs hc" style="left:{70 + i * 330}px;top:470px"><div class="clp"></div><div class="hc-h">{jd}</div>'
                     f'<div class="hc-v" id="{sid}-v{i}">{v}</div><div class="hc-s" id="{sid}-s{i}">{sb}</div></div>' for i, (jd, v, sb, t) in enumerate(items[:3]))
        inner = ('<svg class="abs" style="left:0;top:420px;width:1080px;height:80px" viewBox="0 0 1080 80"><path d="M20 20 Q540 70 1060 20" fill="none" stroke="#6A6A72" stroke-width="3"/></svg>'
                 + cc + f'<div class="abs frame" id="{sid}-fr" style="left:58px;top:458px"></div>'
                 + (f'<div class="abs subl" id="{sid}-sub" style="left:0;right:0;top:900px">{subjudul}</div>' if subjudul else "")
                 + spot(140, 1000, 300) + self.hero(h, 20, .68))
        s, e = self._scene(sid, inner, pill)
        self.js(f'tl.from("#{sid} .hc",{{y:-90,rotation:-8,opacity:0,stagger:.12,duration:.5,ease:"back.out(1.6)"}},{s + .05});')
        for i, (jd, v, sb, t) in enumerate(items[:3]):
            self.js(f'tl.from(["#{sid}-v{i}","#{sid}-s{i}"],{{opacity:0,scale:.5,duration:.3,ease:"back.out(2)"}},{t});')
            self.js(f'tl.from("#{sid}-fr",{{opacity:0,duration:.25}},{t});' if i == 0 else f'tl.to("#{sid}-fr",{{x:{i * 330},duration:.35,ease:"power3.inOut"}},{t - .1});')
        self.arm(h, "r", -125, items[0][3])
        if subjudul:
            self.js(f'tl.from("#{sid}-sub",{{opacity:0,y:14,duration:.35}},{self._t(sid, t_sub, (items[2][3] - s) + .4)});')

    # ---- 9. Kelengkapan dokumen: jemuran 3 dokumen dicentang
    def jemuran_dokumen(self, sid, pill, items):
        """items: 3 x (judul, t_centang)."""
        h = f"{sid}h"
        cc = "".join(f'<div class="abs hc" style="left:{70 + i * 330}px;top:470px"><div class="clp"></div><div class="hc-h sm">{jd}</div>'
                     f'<div class="hc-d">{DOCL}{DOCL}</div><div class="ok5 hcok" id="{sid}-ok{i}">✓</div></div>' for i, (jd, t) in enumerate(items[:3]))
        inner = ('<svg class="abs" style="left:0;top:420px;width:1080px;height:80px" viewBox="0 0 1080 80"><path d="M20 20 Q540 70 1060 20" fill="none" stroke="#6A6A72" stroke-width="3"/></svg>'
                 + cc + f'<div class="abs frame" id="{sid}-fr" style="left:58px;top:458px"></div>' + spot(140, 1000, 300) + self.hero(h, 20, .62))
        s, e = self._scene(sid, inner, pill)
        self.js(f'tl.from("#{sid} .hc",{{y:-90,rotation:-8,opacity:0,stagger:.12,duration:.5,ease:"back.out(1.6)"}},{s + .05});')
        for i, (jd, t) in enumerate(items[:3]):
            self.js(f'tl.from("#{sid}-ok{i}",{{opacity:0,scale:0,duration:.28,ease:"back.out(2.5)"}},{t});')
            self.js(f'tl.from("#{sid}-fr",{{opacity:0,duration:.25}},{t});' if i == 0 else f'tl.to("#{sid}-fr",{{x:{i * 330},duration:.35,ease:"power3.inOut"}},{t - .1});')
        self.arm(h, "r", -125, items[0][1])

    # ---- 10. Satu sumber ke banyak sistem
    def satu_ke_banyak(self, sid, pill, sumber, target, t_centang):
        """sumber: (kicker, judul); target: 3 x (nama, t_garis)."""
        h = f"{sid}h"
        inner = (f'<div class="abs perdes sm5" id="{sid}-src"><div class="pd-k">{sumber[0]}</div><div class="pd-t">{sumber[1]}</div>{DOCL}{DOCL}</div>'
                 + "".join(f'<div class="abs sy" style="left:600px;top:{380 + i * 190}px"><b>{n}</b><div class="ok5 syok" id="{sid}-k{i}">✓</div></div>' for i, (n, t) in enumerate(target[:3]))
                 + '<svg class="abs" style="left:0;top:0;width:1080px;height:1100px" viewBox="0 0 1080 1100">'
                 + "".join(f'<path id="{sid}-l{i}" d="M470 640 C535 640 535 {455 + i * 190} 600 {455 + i * 190}" stroke="{YEL}" stroke-width="5" fill="none" stroke-dasharray="320" stroke-dashoffset="320"/>' for i in range(len(target[:3])))
                 + '</svg>' + spot(540, 1050, 260) + self.hero(h, 490, .5))
        s, e = self._scene(sid, inner, pill)
        self.js(f'tl.from("#{sid}-src",{{x:-60,opacity:0,duration:.4}},{s + .05});tl.from("#{sid} .sy",{{x:60,opacity:0,stagger:.1,duration:.4}},{s + .15});')
        for i, (n, t) in enumerate(target[:3]):
            self.js(f'tl.to("#{sid}-l{i}",{{strokeDashoffset:0,duration:.4}},{t});')
        ks = ",".join(f'"#{sid}-k{i}"' for i in range(len(target[:3])))
        self.js(f'tl.from([{ks}],{{scale:0,opacity:0,stagger:.12,duration:.25,ease:"back.out(2.5)"}},{t_centang});')
        self.arm(h, "l", 150, target[0][1] - .3)
        self.arm(h, "r", -150, target[0][1] - .3)

    # ---- 11. Cocokkan dua sumber: dua buku besar
    def buku_besar(self, sid, pill, kiri, kanan, baris, t_garis, t_centang):
        """kiri/kanan: judul buku (mis. "SPT", "GL"); baris: 3 label."""
        h = f"{sid}h"
        led = lambda x, t: (f'<div class="abs led" style="left:{x}px;top:380px"><div class="led-h">{t}</div>'
                            + "".join(f'<div class="led-r"><span>{r}</span><i></i></div>' for r in baris[:3]) + '</div>')
        lines = "".join(f'<path id="{sid}-r{i}" d="M470 {548 + i * 120} C540 {548 + i * 120} 540 {548 + i * 120} 610 {548 + i * 120}" stroke="{YEL}" stroke-width="5" fill="none" stroke-dasharray="160" stroke-dashoffset="160"/>' for i in range(3))
        cks = "".join(f'<div class="abs ok5" id="{sid}-ok{i}" style="left:1000px;top:{524 + i * 120}px">✓</div>' for i in range(3))
        inner = (led(90, kiri) + led(610, kanan) + f'<svg class="abs" style="left:0;top:0;width:1080px;height:1100px" viewBox="0 0 1080 1100">{lines}</svg>'
                 + cks + spot(540, 1050, 260) + self.hero(h, 485, .55))
        s, e = self._scene(sid, inner, pill)
        self.js(f'tl.from("#{sid} .led",{{y:60,opacity:0,stagger:.12,duration:.45}},{s + .05});')
        self.js(f'tl.to(["#{sid}-r0","#{sid}-r1","#{sid}-r2"],{{strokeDashoffset:0,stagger:.18,duration:.4}},{t_garis});')
        self.js(f'tl.from(["#{sid}-ok0","#{sid}-ok1","#{sid}-ok2"],{{scale:0,opacity:0,stagger:.12,duration:.25,ease:"back.out(2.5)"}},{t_centang});')
        self.arm(h, "l", 150, t_garis)
        self.arm(h, "r", -150, t_garis)

    # ---- 12. Status proses berjalan + antrean stickman
    def status_antrean(self, sid, pill, kartu, peringatan=None, t_peringatan=None):
        """kartu: 1-2 x (judul, status, kuning:bool, t_kartu, t_status)."""
        h = f"{sid}h"
        inner = ""
        for i, (jd, st, kuning, tk, ts) in enumerate(kartu[:2]):
            inner += (f'<div class="abs stc" id="{sid}-k{i}" style="left:90px;top:{330 + i * 230}px"><div class="stc-l">{jd}</div>'
                      f'<div class="stc-r"><span>status</span><b class="{"chipY" if kuning else "chipW"}" id="{sid}-c{i}">{st}</b></div></div>')
        if peringatan:
            inner += f'<div class="abs warn" id="{sid}-w">{peringatan}</div>'
        q = ""
        xs = [-60, 120, 300, 480, 820, 1000]
        for i, x in enumerate(xs):
            q += self.walker(f"{sid}q{i}", x, .85, shade=["#5E5E64", "#55555B", "#66666C"][i % 3])
        q += self.hero(h, 640, .7)
        inner += f'<div class="abs" id="{sid}-queue" style="left:0;top:0;width:1080px;height:1920px">{q}</div>'
        s, e = self._scene(sid, inner, pill, drift=10)
        for i in range(len(xs)):
            self.walk(f"{sid}q{i}", s, e - .3, .3)
        self.walk(h, s, e - .3, .3)
        self.js(f'tl.fromTo("#{sid}-queue",{{x:120}},{{x:-120,duration:{round(e - s, 3)},ease:"none"}},{s});')
        for i, (jd, st, kuning, tk, ts) in enumerate(kartu[:2]):
            self.js(f'tl.from("#{sid}-k{i}",{{y:-40,opacity:0,duration:.4}},{tk});tl.from("#{sid}-c{i}",{{opacity:0,scale:.6,duration:.3,ease:"back.out(2)"}},{ts});')
        if peringatan:
            self.js(f'tl.from("#{sid}-w",{{opacity:0,y:16,duration:.35}},{self._t(sid, t_peringatan, (kartu[-1][4] - s) + .45)});')

    # ---- 13. Rentang waktu: linimasa 3 titik
    def linimasa(self, sid, pill, titik, t_isi, angka_besar=None, t_angka=None, catatan=None, t_catatan=None):
        """titik: 3 x (label, keterangan, t_sorot atau None). Garis kuning terisi dari titik 1 ke 3 di t_isi."""
        h = f"{sid}h"
        xs = [200, 540, 880]
        inner = (f'<div class="abs tlbar"></div><div class="abs tlfill" id="{sid}-f"></div>'
                 + "".join(f'<div class="abs tln" id="{sid}-n{i}" style="left:{xs[i] - 60}px"><div class="tln-m">{lb}</div><div class="tln-d"></div><div class="tln-s">{sb}</div></div>' for i, (lb, sb, t) in enumerate(titik[:3]))
                 + (f'<div class="abs d31" id="{sid}-big">{angka_besar}</div>' if angka_besar else "")
                 + (f'<div class="abs subl" id="{sid}-sub" style="left:0;right:0;top:1000px">{catatan}</div>' if catatan else "")
                 + spot(160, 1000, 260) + self.hero(h, 40, .55))
        s, e = self._scene(sid, inner, pill)
        self.js(f'tl.from("#{sid} .tlbar",{{scaleX:0,transformOrigin:"0 50%",duration:.5}},{s + .05});tl.from("#{sid} .tln",{{opacity:0,y:20,stagger:.1,duration:.3}},{s + .15});')
        for i, (lb, sb, t) in enumerate(titik[:3]):
            if t is not None:
                self.js(f'tl.to("#{sid}-n{i} .tln-d",{{background:"{YEL}",scale:{1.5 if i == 2 else 1.3},duration:.25}},{t});')
        self.js(f'tl.from("#{sid}-f",{{scaleX:0,transformOrigin:"0 50%",duration:.9,ease:"power2.inOut"}},{t_isi});')
        if angka_besar:
            self.js(f'tl.from("#{sid}-big",{{scale:0,opacity:0,duration:.35,ease:"back.out(2.5)"}},{self._t(sid, t_angka, 1.5)});')
        if catatan:
            self.js(f'tl.from("#{sid}-sub",{{opacity:0,y:12,duration:.3}},{self._t(sid, t_catatan, 2.2)});')
        last = [t for (_, _, t) in titik if t is not None]
        self.arm(h, "r", -120, last[-1] if last else t_isi)

    # ---- 14. Pekerjaan menumpuk di periode terakhir
    def menumpuk(self, sid, pill, kartu_judul, kartu_cap, kolom, teks, t_cap, t_jatuh, t_teks, pile=9):
        """kolom: 3 label (mis. ["OKT","NOV","DES"]); kertas menumpuk di kolom terakhir."""
        tr = ""
        for j, (m, x) in enumerate(zip(kolom[:3], [120, 420, 720])):
            n = pile if j == 2 else 1
            tr += f'<div class="abs trm" style="left:{x}px;top:690px">{m}</div>'
            tr += f'<svg class="abs" style="left:{x}px;top:1070px;width:240px;height:66px" viewBox="0 0 240 66"><path d="M4 4 V62 H236 V4" fill="none" stroke="{LINE}" stroke-width="4"/></svg>'
            for k in range(n):
                tr += f'<div class="abs sheet{" pile" if j == 2 else ""}" style="left:{x + 24 + (k % 2) * 10}px;top:{1040 - k * 34}px;transform:rotate({[-3, 2, -1, 3, -2][k % 5]}deg)"></div>'
        inner = (f'<div class="abs kk" id="{sid}-kk"><div class="kk-h">{kartu_judul}</div><div class="kk-x" id="{sid}-x">{kartu_cap}</div></div>'
                 + tr + f'<div class="abs tum" id="{sid}-t">{teks}</div>')
        s, e = self._scene(sid, inner, pill)
        self.js(f'tl.from("#{sid}-kk",{{y:-50,opacity:0,duration:.4}},{s + .05});tl.from("#{sid}-x",{{scale:2.2,opacity:0,rotation:-14,duration:.3,ease:"power4.in"}},{t_cap});')
        self.js(f'tl.from("#{sid} .pile",{{y:-700,opacity:0,stagger:.07,duration:.4,ease:"bounce.out"}},{t_jatuh});')
        self.js(f'tl.from("#{sid}-t",{{scale:0,opacity:0,duration:.3,ease:"back.out(2.5)"}},{t_teks});')

    # ---- 15. Angka turun sampai negatif, terbawa ke dokumen berikutnya
    def grafik_negatif(self, sid, pill, judul, label_negatif, dokumen_berikut, t_garis, t_negatif, t_terbawa):
        """dokumen_berikut: (judul, keterangan). Grafik selalu berlabel 'angka ilustrasi'."""
        h = f"{sid}h"
        inner = (f'<div class="abs chart" style="left:90px;top:330px;width:900px;height:520px"><div class="ch-t">{judul}</div><div class="ch-i">angka ilustrasi</div>'
                 '<svg style="position:absolute;left:30px;top:90px" width="840" height="400" viewBox="0 0 840 400">'
                 '<line x1="0" y1="220" x2="840" y2="220" stroke="#6A6A72" stroke-width="2" stroke-dasharray="10 10"/>'
                 f'<text x="6" y="208" fill="{MUTE}" font-size="22" font-family="Inter" font-weight="700">0</text>'
                 f'<path id="{sid}-pl" d="M40 90 L200 110 L340 130 L470 170 L590 250 L720 320" stroke="#1B1B1F" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="900" stroke-dashoffset="900"/>'
                 f'<path id="{sid}-pn" d="M590 250 L720 320" stroke="{RED}" stroke-width="8" fill="none" stroke-linecap="round" stroke-dasharray="160" stroke-dashoffset="160"/>'
                 f'<circle id="{sid}-pd" cx="720" cy="320" r="14" fill="{RED}"/></svg>'
                 f'<div class="neg" id="{sid}-ng">{label_negatif}</div></div>'
                 f'<svg class="abs" id="{sid}-ar" style="left:640px;top:850px;width:120px;height:110px" viewBox="0 0 120 110"><path d="M60 4 V86 M30 60 L60 92 L90 60" stroke="{YEL}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
                 f'<div class="abs doc sm" id="{sid}-nx" style="left:560px;top:960px"><div class="doc-t">{dokumen_berikut[0]}</div><div class="doc-s">{dokumen_berikut[1]}</div></div>'
                 + spot(160, 1000, 260) + self.hero(h, 50, .62))
        s, e = self._scene(sid, inner, pill)
        self.js(f'tl.from("#{sid} .chart",{{opacity:0,y:40,duration:.4}},{s + .05});tl.to("#{sid}-pl",{{strokeDashoffset:0,duration:1.1,ease:"none"}},{t_garis});')
        self.js(f'tl.to("#{sid}-pn",{{strokeDashoffset:0,duration:.3}},{t_negatif});tl.from("#{sid}-pd",{{scale:0,transformOrigin:"720px 320px",duration:.3,ease:"back.out(3)"}},{t_negatif});tl.from("#{sid}-ng",{{opacity:0,x:-20,duration:.3}},{t_negatif});')
        self.js(f'tl.from("#{sid}-ar",{{opacity:0,y:-30,duration:.35}},{t_terbawa});tl.from("#{sid}-nx",{{opacity:0,y:40,duration:.4,ease:"back.out(1.6)"}},{t_terbawa + .25});')
        self.arm(h, "r", -160, t_negatif)
        self.head(h, 10, t_negatif)

    # ---- 16. Pihak berwenang meminta + harus bisa ditelusuri (lemari arsip)
    def gedung_amplop(self, sid, pill, gedung, isi_amplop, register, t_amplop, t_hilang, t_register):
        """gedung: nama di papan gedung (mis. "KPP"); isi_amplop: teks di amplop; register: (judul, keterangan)."""
        h = f"{sid}h"
        inner = (f'<svg class="abs" style="left:60px;top:560px;width:420px;height:580px" viewBox="0 0 420 580"><path d="M10 120 L210 20 L410 120Z" fill="#101014" stroke="{LINE}" stroke-width="4" stroke-linejoin="round"/>'
                 f'<rect x="30" y="120" width="360" height="456" fill="#101014" stroke="{LINE}" stroke-width="4"/>'
                 + "".join(f'<rect x="{60 + c * 110}" y="{170 + r * 110}" width="70" height="70" fill="none" stroke="{LINE}" stroke-width="3"/>' for r in range(2) for c in range(3))
                 + f'<rect x="160" y="420" width="100" height="156" fill="none" stroke="{LINE}" stroke-width="4"/></svg>'
                 f'<div class="abs sign" style="left:110px;top:610px;width:320px;font-size:46px">{gedung}</div>'
                 f'<div class="abs env" id="{sid}-env"><div class="env-f"></div><span>{isi_amplop}</span></div>'
                 f'<svg class="abs" style="left:560px;top:640px;width:250px;height:495px" viewBox="0 0 250 495"><rect x="3" y="3" width="244" height="490" fill="#101014" stroke="{LINE}" stroke-width="4"/>'
                 + "".join(f'<rect x="20" y="{22 + i * 118}" width="210" height="100" fill="none" stroke="{LINE}" stroke-width="3"/><rect x="100" y="{62 + i * 118}" width="50" height="10" fill="{MUTE}"/>' for i in range(4))
                 + '</svg>'
                 f'<div class="abs drw" id="{sid}-drw"><div class="drw-t">{register[0]}</div><div class="drw-s">{register[1]}</div></div>'
                 + spot(960, 950, 300) + self.hero(h, 830, .72, flip=True))
        s, e = self._scene(sid, inner, pill)
        self.js(f'tl.fromTo("#{sid}-env",{{x:0,y:0,opacity:0,rotation:-20,scale:.6}},{{x:520,y:-90,opacity:1,rotation:8,scale:1,duration:.9,ease:"power2.out"}},{t_amplop});')
        self.arm(h, "r", -60, t_amplop + .3)
        self.js(f'tl.to("#{sid}-env",{{opacity:0,duration:.3}},{t_hilang});')
        self.js(f'tl.from("#{sid}-drw",{{x:-200,opacity:0,duration:.45,ease:"power3.out"}},{t_register - .1});')
        self.arm(h, "r", -100, t_register)

    # ---- 17. Produk: folder + judul + chip isi
    def produk_folder(self, sid, pill, folders, judul, sub, chips):
        """folders: 6 x "00 Nama"; chips: 3 x (html, t); chip ke-3 berwarna kuning."""
        fd = "".join(f'<div class="abs fold" style="left:{90 + (i % 3) * 305}px;top:{330 + (i // 3) * 210}px"><div class="fold-tab"></div><div class="fold-b"><b>{f[:2]}</b><span>{f[3:]}</span></div></div>' for i, f in enumerate(folders[:6]))
        ch = "".join(f'<div class="cnt{" y" if i == 2 else ""}" id="{sid}-c{i}">{c}</div>' for i, (c, t) in enumerate(chips[:3]))
        inner = fd + f'<div class="abs ptitle" id="{sid}-pt">{judul}<br><span>{sub}</span></div><div class="abs cntrow">{ch}</div>'
        s, e = self._scene(sid, inner, pill)
        self.js(f'tl.from("#{sid} .fold",{{y:-120,opacity:0,rotation:-10,stagger:.1,duration:.45,ease:"back.out(1.5)"}},{s + .1});')
        self.js(f'tl.from("#{sid}-pt",{{opacity:0,y:30,duration:.45}},{s + .8});')
        for i, (c, t) in enumerate(chips[:3]):
            self.js(f'tl.from("#{sid}-c{i}",{{opacity:0,scale:.6,duration:.3,ease:"back.out(2)"}},{t});')

    # ---- 18. CTA tanpa harga: kartu produk + tombol diklik
    def cta_kartu(self, sid, pill, judul, sub, tempel, chips, disclaimer, tombol, t_klik, t_panah):
        """tempel: (atas, bawah) mis. ("21 file", "siap edit"); chips: 3 teks, ke-3 kuning."""
        h = f"{sid}h"
        ch = "".join(f'<span{" class=\"y\"" if i == 2 else ""}>{c}</span>' for i, c in enumerate(chips[:3]))
        inner = (f'<div class="abs kitc" id="{sid}-kc" style="left:80px;top:330px;width:720px">'
                 f'<div class="kit-f"><div class="fold-tab"></div><div class="fold-b"><b>{tempel[0]}</b><span>{tempel[1]}</span></div></div>'
                 f'<div class="kit-t">{judul}</div><div class="kit-s">{sub}</div><div class="kit-r">{ch}</div><div class="pr-d">{disclaimer}</div></div>'
                 f'<div class="abs btn2" id="{sid}-b" style="left:80px;top:900px;width:720px">{tombol}</div>'
                 f'<div class="abs cur" id="{sid}-cur">{CURSOR}</div>'
                 f'<svg class="abs" id="{sid}-dn" style="left:400px;top:1030px;width:80px;height:90px" viewBox="0 0 80 90"><path d="M40 6 V70 M16 48 L40 76 L64 48" stroke="{YEL}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
                 + spot(930, 900, 360) + self.hero(h, 830, .9))
        s, e = self._scene(sid, inner, pill)
        self.js(f'tl.from("#{sid}-kc",{{opacity:0,y:40,duration:.4}},{s + .05});tl.from("#{sid}-b",{{opacity:0,y:30,duration:.35}},{s + .2});')
        self.arm(h, "l", 70, s + .2)
        self.js(f'tl.fromTo("#{sid}-cur",{{x:1150,y:1350}},{{x:520,y:960,duration:.55,ease:"power2.inOut"}},{s + .25});')
        self.js(f'tl.to("#{sid}-b",{{scale:.94,duration:.1,yoyo:true,repeat:1}},{t_klik + .05});tl.to("#{sid}-b",{{background:"{YEL}",duration:.2}},{t_klik + .1});')
        self.js(f'tl.from("#{sid}-dn",{{opacity:0,duration:.3}},{t_panah});tl.fromTo("#{sid}-dn",{{y:-12}},{{y:12,duration:.35,repeat:5,yoyo:true,ease:"sine.inOut",immediateRender:false}},{t_panah});')

    # ============================================================ OUTPUT
    def build(self, key=(), cover=None):
        """key: kata-kata yang berwarna kuning di caption. cover: detik frame cover (default 2 dtk setelah scene ke-3 mulai)."""
        W, END = self.W, self.END
        KEY = {norm(k) for k in key}
        caps = []
        for i, w in enumerate(W):
            k = " k" if norm(w["word"]) in KEY else ""
            caps.append(f'<div class="cw{k}" id="cap{i}">{w["word"].rstrip(",.:")}</div>')
            nxt = W[i + 1]["start"] if i + 1 < len(W) else END - .3
            off = min(nxt, w["end"] + .45)
            fd = round(max(.04, min(.14, (off - w["start"]) * .6)), 3)
            self.js(f'tl.fromTo("#cap{i}",{{opacity:0,scale:1.18}},{{opacity:1,scale:1,duration:{fd},ease:"power2.out"}},{w["start"]});tl.set("#cap{i}",{{opacity:0}},{round(off, 3)});')
        rnd = random.Random(11)
        dust = "".join(f'<circle cx="{rnd.randint(0, 1080)}" cy="{rnd.randint(0, 1920)}" r="{rnd.choice([1.2, 1.6, 2, 2.6])}" fill="#fff" opacity="{rnd.choice([.12, .2, .3, .45])}"/>' for _ in range(90))
        body, js = "\n".join(self.BODY), "\n".join(self.JS)
        html = f"""<!doctype html>
<html lang="id" data-resolution="portrait">
<head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>{CSS}
{chr(10).join(self.extra_css)}</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
  <div class="base"></div><div class="grain"></div>
  <svg class="abs" id="dust" style="left:0;top:0;width:1080px;height:1920px" viewBox="0 0 1080 1920">{dust}</svg>
  <div class="floorg"></div><div class="floor"></div>
  {body}
  {f'<div class="tagtl">{self.tag}</div>' if self.tag else ''}
  <div class="caps">{"".join(caps)}</div>
  <div class="vig"></div>
  <audio id="vo" data-start="0" data-duration="{END}" data-track-index="2" data-volume="1" src="assets/voice.wav"></audio>
</div>
<script>
  const tl = gsap.timeline({{ paused: true }});
  tl.to("#dust", {{ y:-60, duration:{END}, ease:"none" }}, 0);
{js}
  window.__timelines = window.__timelines || {{}};
  window.__timelines["main"] = tl;
  tl.seek(0);
</script>
</body></html>
"""
        open(f"{self.out}/index.html", "w").write(html)
        if cover is None:
            ids = list(self.SPAN)
            cover = self.SPAN[ids[min(2, len(ids) - 1)]][0] + 2
        open(f"{self.out}/cover_ms.txt", "w").write(str(int(min(cover, END - 1) * 1000)))
        print("scenes:", {k: (round(a, 2), round(b, 2)) for k, (a, b) in self.SPAN.items()}, "| durasi", END)


CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#0A0A0C}
#root{position:relative;width:1080px;height:1920px;font-family:Inter,sans-serif;color:#ECECEF;overflow:hidden}
.abs{position:absolute}
.base{position:absolute;inset:0;background:radial-gradient(ellipse 90% 60% at 50% 45%,#17171B 0%,#0A0A0C 70%)}
.grain{position:absolute;inset:0;opacity:.09;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='240' height='240'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/></filter><rect width='240' height='240' filter='url(%23n)'/></svg>")}
.vig{position:absolute;inset:0;background:radial-gradient(ellipse 75% 65% at 50% 45%,transparent 55%,rgba(0,0,0,.75) 100%);z-index:8;pointer-events:none}
.floor{position:absolute;left:0;right:0;top:1135px;height:2px;background:linear-gradient(90deg,transparent,#3A3A42 15%,#3A3A42 85%,transparent)}
.floorg{position:absolute;left:0;right:0;top:1137px;height:300px;background:linear-gradient(#141418,transparent)}
.clip{position:absolute;left:0;top:0;width:1080px;height:1920px}
.ent,.cam{position:absolute;inset:0}
.crowd{opacity:.72}
.spot{border-radius:50%;background:radial-gradient(circle,rgba(255,176,70,.16),transparent 62%);z-index:0}
.cone{left:400px;top:270px;width:280px;height:560px;background:linear-gradient(rgba(255,214,140,.08),transparent);clip-path:polygon(25% 0,75% 0,100% 100%,0 100%)}
.tagtl{position:absolute;left:60px;top:150px;z-index:7;font:800 24px Inter;letter-spacing:.08em;color:#ECECEF;border:2px solid #4A4A52;background:#111114;padding:8px 16px;border-radius:8px}
.pill{position:absolute;left:0;right:0;top:232px;margin:auto;width:max-content;z-index:7;font:800 26px Inter;letter-spacing:.16em;color:#ECECEF;background:#121216;border:2px solid #3E3E46;padding:10px 26px;border-radius:10px}
.scr{padding:30px 34px}
.scr-h{font:800 30px Inter;color:#ECECEF;padding-bottom:22px;border-bottom:2px solid #2C2C33;margin-bottom:22px}
.scr-r{display:flex;justify-content:space-between;font:600 28px Inter;color:#8C8C94;padding:14px 0;border-bottom:1px solid #222228}
.scr-r b{color:#ECECEF}
.btn{margin:36px auto 0;width:420px;text-align:center;font:900 30px Inter;letter-spacing:.06em;background:#ECE8DF;color:#141418;padding:22px 0;border-radius:14px}
.cur{left:0;top:0;width:52px;height:68px;z-index:6}
.cur svg{width:100%;height:100%}
.stamp{left:200px;top:640px;width:500px;text-align:center;font:900 70px Inter;letter-spacing:.05em;color:#E5484D;border:8px solid #E5484D;border-radius:18px;padding:12px 0;background:rgba(10,10,12,.82);z-index:6}
.cal{background:#ECE8DF;border-radius:14px;padding:26px 26px 22px;color:#1B1B1F;box-shadow:0 30px 60px rgba(0,0,0,.5)}
.pinb{position:absolute;left:50%;top:-12px;width:22px;height:22px;margin-left:-11px;border-radius:50%;background:#F5B820}
.cal-h{font:900 34px Inter;letter-spacing:.06em;background:#1B1B1F;color:#ECE8DF;margin:-26px -26px 18px;padding:18px 26px;border-radius:14px 14px 0 0}
.cal-w,.cal-g{display:grid;grid-template-columns:repeat(7,1fr);text-align:center;gap:6px 0}
.cal-w{font:800 20px Inter;color:#6A6A72;margin-bottom:8px}
.cal-g span{font:700 26px Inter;color:#55555C;padding:6px 0;border-radius:50%;width:48px;height:48px;margin:auto;line-height:36px}
.cal-g .d1{color:#1B1B1F;font-weight:900}
.cal-f{margin-top:12px;font:800 22px Inter;letter-spacing:.1em;text-transform:uppercase;color:#1B1B1F}
.doc{width:300px;height:300px;background:#ECE8DF;border-radius:12px;padding:26px;color:#1B1B1F;box-shadow:0 26px 50px rgba(0,0,0,.55)}
.doc.new{border:5px solid #F5B820}
.doc-t{font:900 46px Inter}
.doc-s{font:700 24px Inter;color:#6A6A72;margin-bottom:22px}
.ln{height:12px;background:#C9C5BC;border-radius:6px;margin:14px 0}
.ln.s{width:62%}
.doc.sm{width:430px;height:auto}
.doc.sm .doc-t{font-size:34px}
.doc.pp{width:250px;height:280px}
.doc.pp .doc-t{font-size:52px}
.tag12{position:absolute;right:-26px;bottom:24px;font:900 24px Inter;color:#E5484D;border:4px solid #E5484D;padding:6px 12px;border-radius:8px;transform:rotate(-7deg);background:#ECE8DF}
.cab{position:absolute;left:20px;top:110px;font:900 34px Inter;color:#E5484D;border:5px solid #E5484D;padding:4px 12px;border-radius:8px;transform:rotate(-14deg);background:rgba(236,232,223,.9)}
.board{background:#111115;border:3px solid #CFCFD4;border-radius:6px}
.bt{position:absolute;left:30px;top:24px;font:800 40px Inter;color:#ECECEF}
.bf{position:absolute;left:30px;bottom:22px;font:600 22px Inter;color:#8C8C94}
.note{width:128px;height:210px;background:#ECE8DF;color:#1B1B1F;padding:16px 12px;box-shadow:0 14px 26px rgba(0,0,0,.5)}
.note .pin{position:absolute;left:50%;top:-8px;width:16px;height:16px;margin-left:-8px;border-radius:50%;background:#9A9AA0}
.num{font:900 40px Inter}
.note .ln{height:8px;margin:12px 0}
.nl{position:absolute;left:10px;right:8px;bottom:12px;font:800 13px Inter;letter-spacing:.04em}
.note .q{font:900 84px/1 Inter;color:#F5B820;text-align:center;margin-top:4px}
.ck{position:absolute;left:30px;top:66px;width:70px;height:70px}
.note.q5 .ck{display:none}
.chk{width:100%;height:100%}
.big5{left:150px;top:880px;width:600px;text-align:center;font:900 64px/1.05 Inter;color:#F5B820}
.sign{text-align:center;font:900 38px Inter;color:#ECECEF;letter-spacing:.02em}
.chip2{font:900 30px Inter;color:#141418;padding:10px 0;border-radius:8px;width:220px;text-align:center}
.bigq{left:490px;top:640px;width:100px;text-align:center;font:900 110px Inter;color:#F5B820}
.bar7{background:#ECE8DF;color:#1B1B1F;border-radius:18px;padding:34px 40px 40px;box-shadow:0 26px 50px rgba(0,0,0,.55)}
.b7-t{font:900 40px Inter;margin-bottom:70px}
.b7-bar{position:relative;display:flex;height:150px;border:4px solid #1B1B1F;border-radius:12px;overflow:visible}
.b7-a{background:#2A2F3A;display:flex;align-items:center;justify-content:center;border-radius:8px 0 0 8px}
.b7-b{background:#F5B820;display:flex;align-items:center;justify-content:center;border-radius:0 8px 8px 0}
.b7-a b{font:900 64px Inter;color:#ECE8DF}.b7-b b{font:900 64px Inter;color:#1B1B1F}
.b7-m{position:absolute;top:-60px;height:230px;border-left:5px dashed #E5484D}
.b7-m span{position:absolute;left:-90px;top:-6px;width:180px;text-align:center;font:900 24px Inter;color:#E5484D;background:#ECE8DF}
.b7-l{display:flex;justify-content:space-between;font:800 26px Inter;color:#6A6A72;margin-top:30px}
.b7-ok{margin-top:24px;font:800 28px Inter;color:#1B1B1F;background:rgba(69,178,107,.25);border:3px solid #45B26B;padding:10px 18px;border-radius:10px;display:inline-block}
.hc{width:290px;height:390px;background:#ECE8DF;color:#1B1B1F;border-radius:10px;box-shadow:0 26px 40px rgba(0,0,0,.5);overflow:visible}
.clp{position:absolute;left:50%;top:-30px;width:22px;height:50px;margin-left:-11px;background:#8A6A4A;border-radius:4px}
.hc-h{background:#1B1B1F;color:#ECE8DF;font:900 30px Inter;text-align:center;padding:18px 0;border-radius:10px 10px 0 0;letter-spacing:.03em}
.hc-h.sm{font-size:24px;padding:22px 6px}
.hc-v{font:900 150px/1 Inter;text-align:center;margin-top:46px}
.hc-s{font:700 24px Inter;color:#55555C;text-align:center;margin-top:30px;padding:0 14px}
.hc-d{padding:24px 26px}
.hcok{position:absolute;left:50%;bottom:34px;margin-left:-29px}
.frame{width:314px;height:414px;border:6px solid #F5B820;border-radius:14px}
.subl{text-align:center;font:600 34px Inter;color:#A8A8B0}
.ok5{width:58px;height:58px;border-radius:50%;background:#45B26B;color:#fff;font:900 38px/58px Inter;text-align:center}
.perdes{left:170px;top:600px;width:520px;height:390px;background:#ECE8DF;color:#1B1B1F;border-radius:10px;padding:26px 30px;box-shadow:0 26px 50px rgba(0,0,0,.55);transform:rotate(-2deg)}
.pd-k{font:900 22px Inter;letter-spacing:.2em;color:#8C8C94}
.pd-t{font:900 36px/1.1 Inter;margin:8px 0 14px}
.pd-sig{position:absolute;right:26px;bottom:22px;width:190px;height:70px;border:3px dashed #8C8C94;border-radius:8px;font:700 20px/64px Inter;text-align:center;color:#8C8C94}
.perdes.sm5{left:90px;top:420px;width:380px;height:440px;transform:none}
.sy{width:360px;height:150px;background:#ECE8DF;color:#1B1B1F;border-radius:14px;box-shadow:0 20px 40px rgba(0,0,0,.5);padding:0 28px;display:flex;align-items:center}
.sy b{font:900 38px Inter}
.syok{position:absolute;right:22px;top:46px}
.led{width:380px;background:#ECE8DF;color:#1B1B1F;border-radius:14px;padding:24px 26px 30px;box-shadow:0 20px 40px rgba(0,0,0,.5)}
.led-h{font:900 50px Inter;padding-bottom:14px;border-bottom:3px solid #1B1B1F;margin-bottom:12px}
.led-r{height:120px;display:flex;flex-direction:column;justify-content:center;border-bottom:2px dashed #B9B5AC}
.led-r span{font:800 28px Inter}
.led-r i{display:block;height:14px;width:70%;background:#C9C5BC;border-radius:7px;margin-top:12px}
.stc{width:900px;background:#ECE8DF;color:#1B1B1F;border-radius:14px;padding:28px 34px;box-shadow:0 20px 40px rgba(0,0,0,.5)}
.stc-l{font:900 34px Inter;letter-spacing:.02em}
.stc-r{display:flex;align-items:center;gap:20px;margin-top:20px;font:600 28px Inter;color:#6A6A72}
.chipY{font:900 28px Inter;color:#1B1B1F;border:4px solid #F5B820;background:rgba(245,184,32,.25);padding:8px 16px;border-radius:8px}
.chipW{font:900 28px Inter;color:#1B1B1F;border:4px solid #1B1B1F;padding:8px 16px;border-radius:8px}
.warn{left:90px;top:770px;width:900px;text-align:center;font:800 30px Inter;color:#141418;background:#F5B820;padding:16px 0;border-radius:12px}
.tlbar{left:150px;top:760px;width:780px;height:8px;background:#3A3A42;border-radius:4px}
.tlfill{left:150px;top:760px;width:730px;height:8px;background:#F5B820;border-radius:4px}
.tln{top:640px;width:120px;text-align:center}
.tln-m{font:900 52px Inter;color:#ECECEF}
.tln-d{width:44px;height:44px;border-radius:50%;background:#ECE8DF;margin:42px auto 0;border:6px solid #0A0A0C}
.tln-s{font:800 30px Inter;color:#A8A8B0;margin-top:18px;width:220px;margin-left:-50px}
.d31{left:700px;top:400px;width:260px;text-align:center;font:900 150px Inter;color:#F5B820}
.trm{width:240px;text-align:center;font:900 40px Inter;color:#ECECEF}
.sheet{width:190px;height:30px;background:#ECE8DF;border-radius:4px;box-shadow:0 6px 10px rgba(0,0,0,.45)}
.kk{left:300px;top:340px;width:480px;height:250px;background:#ECE8DF;border-radius:14px;color:#1B1B1F;box-shadow:0 20px 40px rgba(0,0,0,.5)}
.kk-h{background:#1B1B1F;color:#ECE8DF;font:900 34px Inter;padding:18px 26px;border-radius:14px 14px 0 0;letter-spacing:.06em}
.kk-x{position:absolute;left:80px;top:120px;font:900 54px Inter;color:#E5484D;border:7px solid #E5484D;padding:6px 20px;border-radius:12px;transform:rotate(-8deg)}
.tum{left:700px;top:600px;width:300px;text-align:center;font:900 46px Inter;color:#F5B820}
.chart{background:#ECE8DF;color:#1B1B1F;border-radius:16px;box-shadow:0 20px 40px rgba(0,0,0,.5)}
.ch-t{position:absolute;left:34px;top:26px;font:900 34px Inter}
.ch-i{position:absolute;right:30px;top:34px;font:italic 600 22px Inter;color:#8C8C94}
.neg{position:absolute;right:40px;bottom:30px;font:900 32px Inter;color:#E5484D}
.env{left:140px;top:820px;width:250px;height:160px;background:#ECE8DF;border-radius:10px;color:#1B1B1F;box-shadow:0 20px 40px rgba(0,0,0,.6);z-index:5}
.env-f{position:absolute;left:0;top:0;width:0;height:0;border-left:125px solid transparent;border-right:125px solid transparent;border-top:70px solid #D6D1C6}
.env span{position:absolute;left:0;right:0;bottom:16px;text-align:center;font:900 24px/1.15 Inter}
.drw{left:410px;top:790px;width:400px;background:#ECE8DF;color:#1B1B1F;border-radius:10px;padding:18px 22px;border:5px solid #F5B820;box-shadow:0 20px 40px rgba(0,0,0,.6);z-index:5}
.drw-t{font:900 30px Inter}
.drw-s{font:700 22px Inter;color:#6A6A72;margin-top:6px}
.fold{width:290px;height:180px}
.fold-tab{width:120px;height:30px;background:#C9A24A;border-radius:10px 10px 0 0}
.fold-b{height:150px;background:#E3B85A;border-radius:0 12px 12px 12px;padding:18px 20px;color:#1B1B1F;box-shadow:0 18px 30px rgba(0,0,0,.5)}
.fold-b b{display:block;font:900 46px Inter}
.fold-b span{font:800 26px Inter}
.ptitle{left:0;right:0;top:790px;text-align:center;font:900 70px/1.05 Inter;color:#ECECEF}
.ptitle span{font:700 34px Inter;color:#A8A8B0}
.cntrow{left:0;right:0;top:1000px;display:flex;justify-content:center;gap:18px}
.cnt{font:700 32px Inter;color:#ECECEF;background:#151519;border:2px solid #3E3E46;padding:16px 22px;border-radius:12px}
.cnt b{font-weight:900;color:#F5B820;font-size:40px}
.cnt.y{background:#F5B820;color:#141418;border-color:#F5B820;font-weight:900}
.kitc{background:#ECE8DF;color:#1B1B1F;border-radius:18px;padding:36px 44px;box-shadow:0 26px 50px rgba(0,0,0,.55)}
.kit-f{position:absolute;right:40px;top:-24px;width:200px;transform:rotate(5deg)}
.kit-f .fold-b{height:120px}
.kit-t{font:900 60px/1.05 Inter;width:420px}
.kit-s{font:700 28px Inter;color:#6A6A72;margin-top:14px}
.kit-r{display:flex;gap:14px;margin-top:28px}
.kit-r span{font:900 30px Inter;border:3px solid #1B1B1F;padding:10px 18px;border-radius:10px}
.kit-r .y{background:#F5B820;border-color:#F5B820}
.pr-d{font:600 19px Inter;color:#8C8C94;margin-top:18px}
.btn2{text-align:center;font:900 46px Inter;background:#ECE8DF;color:#141418;padding:28px 0;border-radius:18px}
.caps{position:absolute;left:0;right:0;top:1175px;height:150px;z-index:9}
.cw{position:absolute;left:0;right:0;top:0;text-align:center;font:900 84px/150px Inter;color:#F4F4F6;letter-spacing:-.01em;opacity:0;
    text-shadow:0 4px 18px rgba(0,0,0,.95),0 0 4px rgba(0,0,0,.9)}
.cw.k{color:#F5B820}
"""
