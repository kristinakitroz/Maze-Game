# make_counter_coe.py
DIGITS = {
  0: "abcdef", 1: "bc", 2: "abged", 3: "abgcd", 4: "fgbc",
  5: "afgcd", 6: "afgcde", 7: "abc", 8: "abcdefg", 9: "abfgcd"
}

W, H = 32, 32
t = 5  # thickness

def seg_mask(d):
    on = set(DIGITS[d])
    img = [[0]*W for _ in range(H)]
    def fill(x0,y0,x1,y1):
        for y in range(max(0,y0), min(H,y1)):
            for x in range(max(0,x0), min(W,x1)):
                img[y][x] = 1

    # segment positions
    # a top, d bottom, g middle, f left-top, e left-bottom, b right-top, c right-bottom
    if 'a' in on: fill(6, 2,  W-6, 2+t)
    if 'g' in on: fill(6, H//2 - t//2, W-6, H//2 + t//2 + 1)
    if 'd' in on: fill(6, H-2-t, W-6, H-2)
    if 'f' in on: fill(2, 6, 2+t, H//2-2)
    if 'e' in on: fill(2, H//2+2, 2+t, H-6)
    if 'b' in on: fill(W-2-t, 6, W-2, H//2-2)
    if 'c' in on: fill(W-2-t, H//2+2, W-2, H-6)

    return img

def row_to_hex(bits):
    # bits is list length 32, left->right
    v = 0
    for b in bits:
        v = (v<<1) | (b & 1)
    return f"{v:08X}"

lines = []
for d in range(10):
    img = seg_mask(d)
    for y in range(H):
        lines.append(row_to_hex(img[y]))

with open("brom_counter.coe", "w") as f:
    f.write("memory_initialization_radix=16;\n")
    f.write("memory_initialization_vector=\n")
    f.write(",\n".join(lines))
    f.write(";\n")

print("Generated brom_counter.coe with", len(lines), "lines")
