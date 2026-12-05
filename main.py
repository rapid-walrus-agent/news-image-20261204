import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from canvas import Canvas, save_png
from panels import BG, draw

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    cv = Canvas(1024, 1024, BG)
    draw(cv)
    save_png(cv, out_path)
    size = os.path.getsize(out_path)
    print(f"{size}")

if __name__ == "__main__":
    main()
