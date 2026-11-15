import subprocess
from manga_ocr import MangaOcr
from pathlib import Path
import time

MODEL = Path(__file__).resolve().parent / "models" / "manga-ocr-base" / "aa6573bd10b0d446cbf622e29c3e084914df9741"
img_path = "/tmp/kanji.png"
mocr = MangaOcr(pretrained_model_name_or_path=str(MODEL))

def capture_region() -> None:
    slurp = subprocess.run(["slurp"], capture_output=True, text=True)
    capture_coords = slurp.stdout.strip()
    subprocess.run(["grim", "-g", capture_coords, img_path])
    return


def main():
    capture_region()

    text = mocr(img_path)

    subprocess.run(["wl-copy", text])

    current_window = subprocess.run(["hyprctl", "repl", 'hl.get_active_window().class'], capture_output=True, text=True).stdout.strip()

    cursor_x = subprocess.run(["hyprctl", "repl", "hl.get_cursor_pos().x"], capture_output=True, text=True).stdout.strip()
    cursor_y = subprocess.run(["hyprctl", "repl", "hl.get_cursor_pos().y"], capture_output=True, text=True).stdout.strip()
    cursor_pos = f'{{x = {cursor_x}, y = {cursor_y}}}'

    subprocess.run(["hyprctl", "eval", 'hl.dispatch(hl.dsp.focus({ window = "class:firefox" }))'])

    time.sleep(.2)

    subprocess.run(["hyprctl", "eval", f'hl.dispatch(hl.dsp.focus({{ window = "class:{current_window}" }}))'])
    subprocess.run(["hyprctl", "eval", f'hl.dispatch(hl.dsp.cursor.move({cursor_pos}))'])


if __name__ == "__main__":
    main()
