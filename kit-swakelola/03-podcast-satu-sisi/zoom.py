import cv2, numpy as np, subprocess, math
SRC, OUT = "raw720.mp4", "zoomed.mp4"
W, H, FPS = 720, 1280, 30
FX, FY = 355.0, 410.0
K = [
 (0.00,1.00),(2.20,1.10),(2.32,1.26),(3.10,1.28),(3.30,1.12),(4.40,1.12),
 (4.55,1.22),(6.20,1.24),(6.60,1.06),(6.80,1.16),(9.99,1.20),
 (10.00,1.00),(10.90,1.00),(11.15,1.18),(12.70,1.20),(12.85,1.08),(13.02,1.08),
 (13.17,1.26),(14.10,1.27),(14.25,1.34),(15.05,1.35),(15.10,1.20),(16.50,1.22),
 (16.62,1.32),(19.99,1.34),
 (20.00,1.00),(20.95,1.02),(21.08,1.17),(22.00,1.18),(22.20,1.10),(24.40,1.12),
 (24.55,1.24),(26.10,1.25),(26.22,1.31),(28.20,1.32),(28.70,1.00),(31.00,1.00),
]
def zoom_at(t):
    for (t0,z0),(t1,z1) in zip(K,K[1:]):
        if t0<=t<=t1:
            if t1-t0<1e-6: return z1
            u=(t-t0)/(t1-t0); u=0.5-0.5*math.cos(math.pi*u)
            return z0+(z1-z0)*u
    return K[-1][1]
dec=subprocess.Popen(["ffmpeg","-v","error","-i",SRC,"-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
enc=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1080x1920","-r",str(FPS),"-i","-","-vf","unsharp=5:5:0.45","-c:v","libx264","-preset","veryfast","-crf","16","-g","30","-pix_fmt","yuv420p",OUT],stdin=subprocess.PIPE)
i=0
while True:
    buf=dec.stdout.read(W*H*3)
    if len(buf)<W*H*3: break
    f=np.frombuffer(buf,np.uint8).reshape(H,W,3); z=zoom_at(i/FPS)
    cw,ch=W/z,H/z
    x0=min(max(FX*(1-1/z),0),W-cw); y0=min(max(FY*(1-1/z),0),H-ch)
    M=np.float32([[1080/cw,0,-x0*1080/cw],[0,1920/ch,-y0*1920/ch]])
    enc.stdin.write(cv2.warpAffine(f,M,(1080,1920),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT).tobytes()); i+=1
enc.stdin.close(); enc.wait(); dec.wait(); print("frames",i)
