import os
import shutil

SRC = "alarm-cat-1024.png"

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, SRC)
    if not os.path.exists(src):
        src = SRC
    for out_dir in ("/output", os.path.join(here, "output")):
        os.makedirs(out_dir, exist_ok=True)
        shutil.copyfile(src, os.path.join(out_dir, "image.png"))
        shutil.copyfile(src, os.path.join(out_dir, SRC))
    print("Wrote image.png from", src)

if __name__ == "__main__":
    main()
