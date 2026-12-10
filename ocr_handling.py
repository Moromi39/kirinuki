import socket
import os
import subprocess
from manga_ocr import MangaOcr
from pathlib import Path
import time

socket_path = '/tmp/kanji-snap-socket'


MODEL = Path(__file__).resolve().parent / "models" / "manga-ocr-base" / "aa6573bd10b0d446cbf622e29c3e084914df9741"
img_path = "/tmp/kanji.png"

is_background = True

mocr = MangaOcr(pretrained_model_name_or_path=str(MODEL))

def handle_ocr() -> bool|str:
    slurp = subprocess.run(["slurp"], capture_output=True, text=True)
    capture_coords = slurp.stdout.strip()
    if not capture_coords:
        print("No region selected\n")
        subprocess.run(["notify-send", "-a", "Kanji Snap", "Kanji Snap Aborted", "No region selected"])
        return False
    subprocess.run(["grim", "-g", capture_coords, img_path])

    print(f'Region {capture_coords} saved to {img_path}')

    text = mocr(img_path)
    # subprocess.run(["wl-copy", text])
    # print(f'Extracted: {text}')
    # subprocess.run(["notify-send", "-a", "Kanji Snap", "Kanji Snap Success", f"Copied to clipboard:\n{text}"])
    
    return text

def handle_window():
    current_window = subprocess.run(["hyprctl", "repl", 'hl.get_active_window().class'], capture_output=True, text=True).stdout.strip()

    cursor_x = subprocess.run(["hyprctl", "repl", "hl.get_cursor_pos().x"], capture_output=True, text=True).stdout.strip()
    cursor_y = subprocess.run(["hyprctl", "repl", "hl.get_cursor_pos().y"], capture_output=True, text=True).stdout.strip()
    cursor_pos = f'{{x = {cursor_x}, y = {cursor_y}}}'

    subprocess.run(["hyprctl", "eval", 'hl.dispatch(hl.dsp.focus({ window = "class:firefox" }))'])

    time.sleep(.2)

    subprocess.run(["hyprctl", "eval", f'hl.dispatch(hl.dsp.focus({{ window = "class:{current_window}" }}))'])
    subprocess.run(["hyprctl", "eval", f'hl.dispatch(hl.dsp.cursor.move({cursor_pos}))'])

def main():
    
    if is_background:
        try:
            os.unlink(socket_path)
        except OSError:
            if os.path.exists(socket_path):
                raise

        server = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        server.bind(socket_path)

        server.listen(1)

        print('Server is listening for incoming connections...')
        subprocess.run(["notify-send", "-a", "Kanji Snap", "Kanji Snap Started", "Listening for incoming connections..."])

        while True:
            connection, client_address = server.accept()

            with connection:

                data = connection.recv(64)

                if not data:
                    print(f"Connection from {client_address} accepted but no data received")
                    subprocess.run(["notify-send", "-a", "Kanji Snap", "Kanji Snap Data Error", f"Connection from {client_address} accepted but no data received"])
                
                print(f'Received: {data.decode().strip()}')

                if data.decode().strip() == "ocr":
                    try:
                        if handle_ocr():
                            handle_window()
                            print('\n')
                    except Exception as e:
                        print(f'Error handling ocr:\n {e}')
                        subprocess.run(["notify-send", "-a", "Kanji Snap", "Kanji Snap Ocr Error", f"Error handling ocr:\n{e}"])

                elif data.decode().strip() == "stop":
                    os.unlink(socket_path)
                    break
    else:
        handle_ocr()
        handle_window()



if __name__ == "__main__":
    main()
    print("Closed")
    subprocess.run(["notify-send", "-a", "Kanji Snap", "Kanji Snap Closed", "Kanji Snap Closed"])

