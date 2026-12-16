# import socket
# import os
import subprocess
from manga_ocr import MangaOcr
from pathlib import Path
import tomllib
# import time

# config_path = Path(__file__).parent / "config.toml"
#
# with open(config_path, "rb") as f:
#     config = tomllib.load(f)
#
# socket_path = config["paths"]["socket"]
#
#
# img_path = config["paths"]["kanji_img"]
#
# mocr = MangaOcr(pretrained_model_name_or_path=str(Path(__file__).resolve().parent / config["paths"]["model_base_path"]))

def handle_ocr(mocr, img_path) -> bool|str:
    slurp = subprocess.run(["slurp"], capture_output=True, text=True)
    capture_coords = slurp.stdout.strip()
    if not capture_coords:
        print("No region selected\n")
        subprocess.run(["notify-send", "-a", "Kanji Snap", "Kanji Snap Aborted", "No region selected"])
        return False
    subprocess.run(["grim", "-g", capture_coords, img_path])

    print(f'Region {capture_coords} saved to {img_path}')

    text = mocr(img_path)
    subprocess.run(["wl-copy", text])
    # print(f'Extracted: {text}')
    # subprocess.run(["notify-send", "-a", "Kanji Snap", "Kanji Snap Success", f"Copied to clipboard:\n{text}"])
    
    return text

#left over from prototype
# def main():
#
#     if is_background:
#         try:
#             os.unlink(socket_path)
#         except OSError:
#             if os.path.exists(socket_path):
#                 raise
#
#         server = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
#         server.bind(socket_path)
#
#         server.listen(1)
#
#         print('Server is listening for incoming connections...')
#         subprocess.run(["notify-send", "-a", "Kanji Snap", "Kanji Snap Started", "Listening for incoming connections..."])
#
#         while True:
#             connection, client_address = server.accept()
#
#             with connection:
#
#                 data = connection.recv(64)
#
#                 if not data:
#                     print(f"Connection from {client_address} accepted but no data received")
#                     subprocess.run(["notify-send", "-a", "Kanji Snap", "Kanji Snap Data Error", f"Connection from {client_address} accepted but no data received"])
#
#                 print(f'Received: {data.decode().strip()}')
#
#                 if data.decode().strip() == "ocr":
#                     try:
#                         if handle_ocr():
#                             handle_window()
#                             print('\n')
#                     except Exception as e:
#                         print(f'Error handling ocr:\n {e}')
#                         subprocess.run(["notify-send", "-a", "Kanji Snap", "Kanji Snap Ocr Error", f"Error handling ocr:\n{e}"])
#
#                 elif data.decode().strip() == "stop":
#                     os.unlink(socket_path)
#                     break
#     else:
#         handle_ocr()
#
#
#
# if __name__ == "__main__":
#     main()
#     print("Closed")
#     subprocess.run(["notify-send", "-a", "Kanji Snap", "Kanji Snap Closed", "Kanji Snap Closed"])
#
