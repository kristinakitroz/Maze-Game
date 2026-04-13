from PIL import Image

IMG_PATH = r"C:\Users\Kristina's PC\Desktop\7 semestar\NKA\Maze Game\sliki\shieldresized.png"
OUT_COE  = r"C:\Users\Kristina's PC\Desktop\7 semestar\NKA\Maze Game\sliki\shield2bit.coe"

W = 32
H = 32

# отвори слика во RGB
img = Image.open(IMG_PATH).convert("RGB")

if img.size != (W, H):
    raise SystemExit(f"ERROR: Image is {img.size}, must be {(W, H)}")

pixels = list(img.getdata())  # W*H tuples (R,G,B)

coe_data = []

for (r, g, b) in pixels:
    # 00 = транспарентно (бело / позадина)
    if r > 240 and g > 240 and b > 240:
        coe_data.append("00")

    # 01 = црно (outline)
    elif r < 50 and g < 50 and b < 50:
        coe_data.append("01")

    # 10 = сино (fill)
    elif b > 150 and r < 100:
        coe_data.append("10")

    else:
        # сè друго -> транспарентно
        coe_data.append("00")

with open(OUT_COE, "w", newline="\n") as f:
    f.write("memory_initialization_radix=2;\n")
    f.write("memory_initialization_vector=\n")
    f.write(",\n".join(coe_data))
    f.write(";\n")

print("OK ✅ 2-bit COE generated:", OUT_COE)
