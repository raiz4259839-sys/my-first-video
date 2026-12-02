import os, math
from PIL import Image, ImageDraw, ImageFont

W, H = 1280, 720
FPS = 24
DUR = 10
N = FPS * DUR
OUT = "frames"
os.makedirs(OUT, exist_ok=True)

def font(sz):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(p):
            return ImageFont.truetype(p, sz)
    return ImageFont.load_default()

F_BIG = font(72)
F_MED = font(44)
F_SMALL = font(32)

def draw_milo(d, x, y, s=1.0, walk=0.0, gasp=False):
    # y = ground / feet baseline, x = centre
    # legs
    leg = int(70*s)
    swing = int(28*s*math.sin(walk))
    d.line([(x, y-leg), (x-swing, y)], fill=(30,30,30), width=int(8*s))
    d.line([(x, y-leg), (x+swing, y)], fill=(30,30,30), width=int(8*s))
    # body - orange t-shirt
    d.line([(x, y-leg), (x, y-leg-90*s)], fill=(255,140,66), width=int(14*s))
    # arms
    arm = int(22*s*math.sin(walk+1))
    d.line([(x, y-leg-75*s), (x-45*s, y-leg-30*s+arm)], fill=(30,30,30), width=int(7*s))
    d.line([(x, y-leg-75*s), (x+45*s, y-leg-30*s-arm)], fill=(30,30,30), width=int(7*s))
    # head - tall oval face
    cx, cy = x, y-leg-150*s
    d.ellipse([cx-42*s, cy-58*s, cx+42*s, cy+58*s], fill=(255,246,232), outline=(30,30,30), width=int(5*s))
    # messy hair - soft wavy locks
    for dx, dy, r in [(-30,-52,26), (-8,-62,28), (16,-60,26), (34,-48,22), (-42,-38,18), (42,-36,18)]:
        d.ellipse([cx+dx*s-r*s, cy+dy*s-r*s, cx+dx*s+r*s, cy+dy*s+r*s], fill=(40,30,25))
    # eyes - big ovals
    d.ellipse([cx-26*s, cy-18*s, cx-6*s, cy+14*s], fill=(255,255,255), outline=(30,30,30), width=3)
    d.ellipse([cx+6*s, cy-18*s, cx+26*s, cy+14*s], fill=(255,255,255), outline=(30,30,30), width=3)
    d.ellipse([cx-18*s, cy-6*s, cx-10*s, cy+8*s], fill=(30,30,30))
    d.ellipse([cx+10*s, cy-6*s, cx+18*s, cy+8*s], fill=(30,30,30))
    # mouth - gasp oval if gasp else smile
    if gasp:
        d.ellipse([cx-14*s, cy+28*s, cx+14*s, cy+52*s], fill=(30,30,30))
    else:
        d.arc([cx-18*s, cy+22*s, cx+18*s, cy+48*s], 20, 160, fill=(30,30,30), width=int(5*s))

for i in range(N):
    t = i / FPS
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    if t < 3.5:
        # Scene 1: cream, Milo walks across
        d.rectangle([0,0,W,H], fill=(255,246,232))
        d.rectangle([0,560,W,H], fill=(120,200,120))
        # sun moving
        sx = 150 + int(40*t)
        d.ellipse([sx,80,sx+110,190], fill=(255,200,0), outline=(255,160,0), width=4)
        # clouds drifting
        cx = int((t*60) % 1400) - 100
        d.ellipse([cx,100,cx+180,160], fill=(255,255,255))
        d.ellipse([cx+60,80,cx+220,150], fill=(255,255,255))
        x = 100 + int((t/3.5)*1000)
        draw_milo(d, x, 560, s=1.0, walk=t*8)
        d.text((80, 40), "Hello, I'm Milo!", font=F_BIG, fill=(30,30,30))
        d.text((80, 130), "Walking across — made with code, not a still image", font=F_SMALL, fill=(80,80,80))
    elif t < 7.0:
        # Scene 2: blue, bouncing ball + big number
        tt = t - 3.5
        d.rectangle([0,0,W,H], fill=(70,140,220))
        d.rectangle([0,560,W,H], fill=(40,80,40))
        # clouds
        cx = int((tt*80) % 1400) - 100
        d.ellipse([cx,180,cx+200,240], fill=(255,255,255))
        # bouncing ball
        by = 480 - int(abs(math.sin(tt*4))*220)
        d.ellipse([580, by, 700, by+120], fill=(255,80,80), outline=(255,255,255), width=5)
        d.text((80, 40), "GitHub + FFmpeg = Video", font=F_BIG, fill=(255,255,255))
        # big number sliding in
        nx = 700 - int(max(0, 1-tt)*400)
        d.text((nx, 220), "2002", font=font(160), fill=(255,220,0))
        draw_milo(d, 250, 560, s=0.9, walk=tt*6, gasp=True)
        d.text((80, 620), "Milo points, the ball bounces, the number slides in", font=F_SMALL, fill=(255,255,255))
    else:
        # Scene 3: dark, stars / fireworks, Milo centre gasp
        tt = t - 7.0
        d.rectangle([0,0,W,H], fill=(14,14,16))
        d.rectangle([0,560,W,H], fill=(30,60,35))
        # stars twinkling
        for k in range(40):
            sx = (k*173) % W
            sy = (k*97) % 300
            r = 2 + int(2*math.sin(tt*5+k))
            d.ellipse([sx, sy, sx+r*2, sy+r*2], fill=(212,165,55))
        # fireworks - kept to the sides, away from Milo in the centre
        for k, col in enumerate([(255,80,80),(255,220,0)]):
            fx, fy = 180+k*920, 220
            rad = int(30 + 40*abs(math.sin(tt*3+k)))
            for a in range(0, 360, 30):
                ex = fx + int(rad*math.cos(math.radians(a)))
                ey = fy + int(rad*math.sin(math.radians(a)))
                d.line([(fx,fy),(ex,ey)], fill=col, width=4)
        draw_milo(d, 640, 560, s=1.2, walk=0, gasp=True)
        d.text((330, 40), "Made with GitHub", font=F_BIG, fill=(212,165,55))
        d.text((380, 130), "Real motion in every shot", font=F_MED, fill=(255,255,255))
    img.save(f"{OUT}/frame_{i:04d}.png")

print(f"rendered {N} frames to {OUT}")
