#!/usr/bin/env python3
"""Draw 'Tiny Robot Coffee Buddy' — a round cream robot hugging an
oversized terracotta mug, eyes closed in bliss, steam curling into a heart.
Fresh artwork for make.fun bounty u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f.
Renders 1024x1024 PNG (robot.png), no text anywhere in the image."""

from PIL import Image, ImageDraw, ImageFilter

S = 2  # supersample factor
W = H = 1024 * S

# ---- palette (warm, cozy) ----
PEACH_BG   = (255, 214, 170, 255)
PEACH_DEEP = (250, 196, 143, 255)
CREAM      = (255, 243, 224, 255)
CREAM_SHADE= (243, 220, 188, 255)
CREAM_DARK = (226, 196, 158, 255)
TERRA      = (198, 110, 71, 255)
TERRA_DEEP = (172, 84, 48, 255)
TERRA_LITE = (224, 143, 102, 255)
COFFEE     = (94, 58, 32, 255)
COFFEE_LITE= (122, 78, 46, 255)
BROWN      = (74, 48, 34, 255)
BLUSH      = (244, 164, 150, 255)
STEAM      = (255, 250, 240, 255)
GOLD       = (232, 178, 84, 255)

img = Image.new("RGB", (W, H), PEACH_BG)
d = ImageDraw.Draw(img, "RGBA")

# ---- soft radial glow behind the robot ----
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse([512*S-430*S, 512*S-430*S, 512*S+430*S, 512*S+430*S],
           fill=(255, 236, 205, 160))
glow = glow.filter(ImageFilter.GaussianBlur(90*S))
img.paste(glow, (0, 0), glow)
d = ImageDraw.Draw(img, "RGBA")

# ---- ground shadow ----
d.ellipse([512*S-330*S, 880*S-42*S, 512*S+330*S, 880*S+42*S],
          fill=(214, 148, 102, 110))

# ---- antenna (moved to the left so the steam heart can float above the head) ----
d.rounded_rectangle([330*S-14*S, 96*S, 330*S+14*S, 158*S], radius=14*S, fill=CREAM_DARK)
d.ellipse([330*S-34*S, 60*S, 330*S+34*S, 128*S], fill=GOLD)
d.ellipse([330*S-34*S, 60*S, 330*S+34*S, 128*S], outline=(214, 150, 58, 255), width=4*S)
d.ellipse([330*S-16*S, 72*S, 330*S+2*S, 96*S], fill=(255, 236, 180, 255))

# ---- robot body: big round cream blob (fills ~80% of frame) ----
# main body
d.rounded_rectangle([512*S-315*S, 130*S, 512*S+315*S, 930*S], radius=300*S, fill=CREAM)
# soft belly shading (lower right)
shade = Image.new("RGBA", (W, H), (0, 0, 0, 0))
sd = ImageDraw.Draw(shade)
sd.ellipse([512*S-260*S, 560*S, 512*S+330*S, 960*S], fill=(232, 200, 160, 90))
shade = shade.filter(ImageFilter.GaussianBlur(60*S))
img.paste(shade, (0, 0), shade)
d = ImageDraw.Draw(img, "RGBA")
# body outline, tidy edge
d.rounded_rectangle([512*S-315*S, 130*S, 512*S+315*S, 930*S], radius=300*S,
                    outline=CREAM_DARK, width=7*S)

# ---- ears / side bolts ----
for cx in (512*S-315*S, 512*S+315*S):
    d.ellipse([cx-26*S, 470*S, cx+26*S, 522*S], fill=CREAM_DARK)
    d.ellipse([cx-14*S, 482*S, cx+14*S, 510*S], fill=GOLD)

# ---- face: giant glossy closed-bliss eyes (arched happy curves) ----
# left eye: thick arc like an upside-down U (happy closed eye)
for cx in (512*S-150*S, 512*S+150*S):
    d.arc([cx-78*S, 330*S, cx+78*S, 470*S], start=200, end=340,
          fill=BROWN, width=26*S)
    # glossy lash dots at the ends
    d.ellipse([cx-86*S, 396*S, cx-62*S, 420*S], fill=BROWN)
    d.ellipse([cx+62*S, 396*S, cx+86*S, 420*S], fill=BROWN)
# blush cheeks
for cx in (512*S-238*S, 512*S+238*S):
    d.ellipse([cx-52*S, 452*S, cx+52*S, 496*S], fill=(244, 164, 150, 200))
# small smile
d.arc([512*S-52*S, 470*S, 512*S+52*S, 548*S], start=15, end=165,
      fill=BROWN, width=16*S)

# ---- chest panel: tiny heart badge ----
d.ellipse([512*S-30*S, 560*S, 512*S+30*S, 620*S], fill=(255, 214, 170, 255))
d.ellipse([512*S-30*S, 560*S, 512*S+30*S, 620*S], outline=CREAM_DARK, width=4*S)
# mini heart in badge
def heart(dd, cx, cy, s, color):
    pts = []
    import math
    for t in range(0, 361, 2):
        a = math.radians(t)
        x = 16 * math.sin(a) ** 3
        y = 13 * math.cos(a) - 5 * math.cos(2*a) - 2 * math.cos(3*a) - math.cos(4*a)
        pts.append((cx + x * s, cy - y * s))
    dd.polygon(pts, fill=color)
heart(d, 512*S, 592*S, 1.1*S, TERRA)

# ---- mug: oversized terracotta, in front of body, lower centre ----
# mug body (slightly tapered): polygon + rounded bottom
d.rounded_rectangle([512*S-205*S, 640*S, 512*S+205*S, 940*S], radius=42*S, fill=TERRA)
d.rounded_rectangle([512*S-205*S, 640*S, 512*S+205*S, 940*S], radius=42*S,
                    outline=TERRA_DEEP, width=6*S)
# mug shading on right side
mugshade = Image.new("RGBA", (W, H), (0, 0, 0, 0))
md = ImageDraw.Draw(mugshade)
md.rounded_rectangle([512*S+120*S, 660*S, 512*S+205*S, 920*S], radius=40*S,
                     fill=(140, 60, 30, 70))
mugshade = mugshade.filter(ImageFilter.GaussianBlur(18*S))
img.paste(mugshade, (0, 0), mugshade)
d = ImageDraw.Draw(img, "RGBA")
# coffee surface ellipse at the top of the mug
d.ellipse([512*S-188*S, 618*S, 512*S+188*S, 676*S], fill=COFFEE)
d.ellipse([512*S-188*S, 618*S, 512*S+188*S, 676*S], outline=TERRA_DEEP, width=5*S)
d.ellipse([512*S-120*S, 630*S, 512*S-40*S, 656*S], fill=COFFEE_LITE)
# cream band on the mug with a small heart
d.rectangle([512*S-205*S, 760*S, 512*S+205*S, 812*S], fill=(255, 236, 205, 255))
d.rectangle([512*S-205*S, 760*S, 512*S+205*S, 812*S], outline=TERRA_DEEP, width=3*S)
heart(d, 512*S, 786*S, 1.6*S, TERRA)
# mug handle on the right (drawn before the arms so it stays visible
# above the hugging arm)
d.arc([512*S+178*S, 688*S, 512*S+318*S, 842*S], start=270, end=90,
      fill=TERRA, width=36*S)
d.arc([512*S+178*S, 688*S, 512*S+318*S, 842*S], start=270, end=90,
      fill=TERRA_DEEP, width=6*S)

# ---- arms: cream, wrapping around the mug from both sides ----
# thick cream strokes with outline effect via layered lines
def arm(points, color, width):
    d.line(points, fill=color, width=width, joint="curve")

# outline pass (slightly wider, darker) then cream pass; arms start deep
# inside the body so they read as attached, not floating
arm([(512*S-272*S, 672*S), (512*S-252*S, 782*S), (512*S-196*S, 816*S)], CREAM_DARK, 88*S)
arm([(512*S-266*S, 672*S), (512*S-252*S, 780*S), (512*S-198*S, 814*S)], CREAM, 72*S)
arm([(512*S+272*S, 672*S), (512*S+252*S, 782*S), (512*S+196*S, 816*S)], CREAM_DARK, 88*S)
arm([(512*S+266*S, 672*S), (512*S+252*S, 780*S), (512*S+198*S, 814*S)], CREAM, 72*S)
# little mitten hands on the mug front
for cx in (512*S-178*S, 512*S+178*S):
    d.ellipse([cx-40*S, 786*S, cx+40*S, 852*S], fill=CREAM)
    d.ellipse([cx-40*S, 786*S, cx+40*S, 852*S], outline=CREAM_DARK, width=5*S)
    d.ellipse([cx-22*S, 800*S, cx+6*S, 822*S], fill=(255, 255, 255, 160))

# ---- steam curling into a heart above the head ----
# two wavy steam trails rising from the coffee, curling OUTWARD around the
# face (never across the eyes) and up past the head, fading as they rise
def steam_trail(ctrl, phase):
    import math
    # smooth polyline through control points, with a gentle sine wobble
    pts = []
    nseg = 26
    for i in range(len(ctrl) - 1):
        x0, y0 = ctrl[i]
        x1, y1 = ctrl[i + 1]
        for j in range(nseg):
            t = j / nseg
            # smoothstep interpolation between control points
            s = t * t * (3 - 2 * t)
            x = x0 + (x1 - x0) * s
            y = y0 + (y1 - y0) * s
            x += math.sin((i * nseg + j) * 0.55 + phase) * 7
            pts.append((x * S, y * S))
    pts.append((ctrl[-1][0] * S, ctrl[-1][1] * S))
    # draw in chunks, fading toward the top so it reads as steam, not string
    n = len(pts)
    for k in range(n - 1):
        a = int(235 - 150 * (k / n))
        d.line([pts[k], pts[k + 1]], fill=(255, 250, 240, a), width=13*S)

steam_trail([(400, 620), (330, 520), (252, 430), (272, 330), (298, 220), (300, 178)], 0.0)
steam_trail([(624, 620), (694, 520), (772, 430), (752, 330), (726, 220), (724, 178)], 2.1)
# steam puffs where the trails end, beside the head
for cx, cy, r in ((300, 175, 17), (724, 175, 17)):
    d.ellipse([cx*S-r*S, cy*S-r*S, cx*S+r*S, cy*S+r*S], fill=(255, 250, 240, 220))
# heart made of steam, floating above the head (antenna moved aside)
heart(d, 512*S, 96*S, 3.0*S, STEAM)
heart(d, 512*S, 96*S, 2.2*S, (255, 214, 170, 255))

# ---- tiny feet peeking under the mug ----
for cx in (512*S-150*S, 512*S+150*S):
    d.rounded_rectangle([cx-52*S, 906*S, cx+52*S, 950*S], radius=22*S, fill=CREAM_DARK)
    d.rounded_rectangle([cx-52*S, 906*S, cx+52*S, 950*S], radius=22*S,
                        outline=(206, 172, 132, 255), width=4*S)

img = img.resize((1024, 1024), Image.LANCZOS)
img.save("robot.png", "PNG", optimize=True)
print("saved robot.png")
