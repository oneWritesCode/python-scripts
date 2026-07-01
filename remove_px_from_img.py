from PIL import Image
import numpy as np


def recolor(
    input_path,
    output_path,
    target_color,  # (R, G, B) - the color in the image you want to change
    replacement_color=None,  # (R, G, B) or None - if None, matched pixels become transparent
    tolerance=30,  # how close a pixel must be to target_color to count as a match
):
    img = Image.open(input_path).convert("RGBA")
    arr = np.array(img).astype(float)
    R, G, B, A = arr[..., 0], arr[..., 1], arr[..., 2], arr[..., 3]

    tR, tG, tB = target_color

    # Euclidean distance from each pixel to the target color
    dist = np.sqrt((R - tR) ** 2 + (G - tG) ** 2 + (B - tB) ** 2)
    mask = dist <= tolerance  # pixels considered a "match"

    if replacement_color is not None:
        rR, rG, rB = replacement_color
        R[mask] = rR
        G[mask] = rG
        B[mask] = rB
        # alpha untouched - stays opaque (or whatever it already was)
    else:
        A[mask] = 0  # make matched pixels transparent

    out = np.dstack([R, G, B, A]).astype(np.uint8)
    Image.fromarray(out, "RGBA").save(output_path)



recolor(
    "input.png", "output1.png", target_color=(255, 0, 0), replacement_color=(49, 41, 64)
)
# recolor("input.png", "output.png", target_color=(255,0,0))  # red -> transparent
