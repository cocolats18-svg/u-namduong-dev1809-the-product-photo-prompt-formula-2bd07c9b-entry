import os

TEXT = '''FORMULA — swap only [product] + [finish]: "Studio e-commerce photo of [product] in [finish], centred, filling 80% of frame, on [background: seamless warm-white sweep], [lighting: big softbox upper-left, bounce card right, soft contact shadow], [angle: three-quarter, slightly above], [lens: 85mm f/8, sharp front-to-back], [style: clean premium catalogue, true colour, square crop]; no hands, props, text or clutter."
EXAMPLE: "Studio e-commerce photo of a stoneware mug in matte sage glaze, centred, filling 80% of frame, on a seamless warm-white sweep, big softbox upper-left, bounce card right, soft contact shadow, three-quarter view slightly above, 85mm f/8 sharp front-to-back, clean premium catalogue, true colour, square crop; no hands, props, text or clutter."'''

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")

if __name__ == "__main__":
    main()
