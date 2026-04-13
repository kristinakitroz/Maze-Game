from PIL import Image

IMG_PATH = r"C:\Users\Kristina's PC\Desktop\7 semestar\NKA\Maze Game\sliki\instructions.png"
OUT_COE  = r"C:\Users\Kristina's PC\Desktop\7 semestar\NKA\Maze Game\sliki\instructions.coe"

W = 266
H = 768
DEPTH = 1024  # колку редови во меморија

# отвори RGB слика
img = Image.open(IMG_PATH).convert("RGB")

if img.size != (W, H):
    raise SystemExit(f"ERROR: Image is {img.size}, must be {(W, H)}")

pixels = list(img.getdata())  # (R, G, B)

lines = []
for y in range(H):
    row = pixels[y*W:(y+1)*W]
    line = ""

    for r, g, b in row:
        # бело -> 1
        if r > 240 and g > 240 and b > 240:
            line += "1"
        # розево (сѐ друго) -> 0
        else:
            line += "0"

    lines.append(line)

# ако DEPTH > H, дополни со нули
zero_line = "0" * W
while len(lines) < DEPTH:
    lines.append(zero_line)

with open(OUT_COE, "w", newline="\n") as f:
    f.write("memory_initialization_radix=2;\n")
    f.write("memory_initialization_vector=\n")
    f.write(",\n".join(lines))
    f.write(";\n")

print("OK ✅ COE generated:", OUT_COE)
