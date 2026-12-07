"""Zoom in/out digital (punch-in) ala editing klip podcast.
Crop dari sumber 720x1280, titik fokus wajah tetap di posisinya, lalu upscale ke 1080x1920."""
import cv2, numpy as np, subprocess, math

SRC, OUT = "raw720.mp4", "zoomed.mp4"
W, H, FPS, N = 720, 1280, 30, 930
FX, FY = 357.0, 430.0  # titik fokus (wajah) di frame 720p

# (waktu, zoom). Interpolasi ease-in-out antar titik; titik berdekatan = punch-in cepat.
K = [
    (0.00, 1.00), (2.70, 1.10),               # dorong pelan saat hook
    (2.86, 1.26), (4.10, 1.28),               # punch "UKPBJ dua kali"
    (4.40, 1.12), (4.95, 1.12),
    (5.10, 1.24), (6.30, 1.25),               # punch "HPS-nya masuk akal"
    (6.80, 1.06), (9.40, 1.18), (9.99, 1.18), # tarik keluar, dorong lagi "sumber harga"
    (10.00, 1.00), (10.62, 1.00),             # cut seq 2: wide
    (10.75, 1.18), (12.30, 1.20),             # "Nota survei ... WhatsApp"
    (12.40, 1.08), (12.48, 1.08),
    (12.60, 1.26), (13.90, 1.27),             # "reviu KAK nggak dicatat"
    (14.27, 1.34), (16.40, 1.36),             # "biaya tak terduga" paling dekat
    (16.75, 1.04), (17.30, 1.04),             # napas: wide
    (17.45, 1.22), (18.38, 1.24),             # "keliru"
    (18.48, 1.32), (19.99, 1.33),             # "paket ketahan"
    (20.00, 1.00), (22.05, 1.02),             # cut seq 3: wide, lega
    (24.00, 1.12), (24.10, 1.17), (25.40, 1.18),  # "Kit HPS ..." / "Dua puluh template"
    (25.55, 1.24), (27.30, 1.25),             # "tiga alat Excel"
    (27.80, 1.00), (31.00, 1.00),             # keluar ke wide untuk kartu produk + CTA tunjuk bawah
]

def zoom_at(t):
    for (t0, z0), (t1, z1) in zip(K, K[1:]):
        if t0 <= t <= t1:
            if t1 - t0 < 1e-6:
                return z1
            u = (t - t0) / (t1 - t0)
            u = 0.5 - 0.5 * math.cos(math.pi * u)
            return z0 + (z1 - z0) * u
    return K[-1][1]

dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", SRC, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", str(FPS), "-i", "-",
                        "-vf", "unsharp=5:5:0.45", "-c:v", "libx264", "-crf", "16", "-g", "30", "-pix_fmt", "yuv420p", OUT], stdin=subprocess.PIPE)
i = 0
while True:
    buf = dec.stdout.read(W * H * 3)
    if len(buf) < W * H * 3:
        break
    f = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
    z = zoom_at(i / FPS)
    cw, ch = W / z, H / z
    x0 = min(max(FX * (1 - 1 / z), 0), W - cw)
    y0 = min(max(FY * (1 - 1 / z), 0), H - ch)
    M = np.float32([[1080 / cw, 0, -x0 * 1080 / cw], [0, 1920 / ch, -y0 * 1920 / ch]])
    out = cv2.warpAffine(f, M, (1080, 1920), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT)
    enc.stdin.write(out.tobytes())
    i += 1
enc.stdin.close(); enc.wait(); dec.wait()
print("frames", i)
