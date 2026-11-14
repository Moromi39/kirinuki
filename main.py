import subprocess
from manga_ocr import MangaOcr

img_path = "/tmp/kanji.png"
mocr = MangaOcr()

def capture_region() -> None:
    slurp = subprocess.run(["slurp"], capture_output=True, text=True)
    capture_coords = slurp.stdout.strip()
    subprocess.run(["grim", "-g", capture_coords, img_path])
    return


def main():
    capture_region()
    text = mocr(img_path)
    print(text)



if __name__ == "__main__":
    main()
