from PIL import Image

# ===== PATHS =====
IMG_PATH = r"C:\Users\Kristina's PC\Desktop\7 semestar\NKA\Maze Game\sliki\smiley2bitresized.png"
OUT_COE  = r"C:\Users\Kristina's PC\Desktop\7 semestar\NKA\Maze Game\sliki\smiley.coe"

# ===== DIMENSIONS =====
W = 32
H = 32
DEPTH = 64   # BRAM depth (rows)

# ===== OPEN IMAGE =====
img = Image.open(IMG_PATH).convert("RGB")
img = img.resize((W, H), Image.Resampling.NEAREST)

pix = img.load()
assert pix is not None

# ===== PIXEL → 2 BIT FUNCTION =====
def pixel_to_2bit(r, g, b):
    # 00 → позадина (бела)
    if r > 230 and g > 230 and b > 230:
        return "00"

    # 01 → црно (outline / очи / уста)
    if r < 60 and g < 60 and b < 60:
        return "01"

    # 10 → лилаво (внатрешност/лице + рогови)
    # purple-ish: B највисоко, G ниско, R средно/низко
    # + малку толеранција за градиент/сенки
    if (b > 90 and g < 110 and r < 160) and (b - g > 50) and (b - r > 10):
        return "10"

    # 11 → fallback (ако има анти-алиасинг или чудна нијанса)
    # најчесто ќе биде некоја нијанса блиска до лилаво или сиво
    return "11"

# ===== BUILD COE LINES =====
lines = []

for y in range(H):
    row_bits = ""
    for x in range(W):
        r, g, b = pix[x, y]
        row_bits += pixel_to_2bit(r, g, b)
    lines.append(row_bits)

# padding ако треба
zero_line = "00" * W
while len(lines) < DEPTH:
    lines.append(zero_line)

# ===== WRITE COE =====
with open(OUT_COE, "w", newline="\n") as f:
    f.write("memory_initialization_radix=2;\n")
    f.write("memory_initialization_vector=\n")
    f.write(",\n".join(lines))
    f.write(";\n")

print("✅ OK – 2-bit COE generated:", OUT_COE)
