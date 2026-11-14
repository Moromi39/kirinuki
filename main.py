import subprocess

def main():
    slurp = subprocess.run(["slurp"], capture_output=True, text=True)
    capture_coords = slurp.stdout.strip()
    kanji_pic = subprocess.run(["grim", "-g", capture_coords, "/tmp/kanji.png"])

if __name__ == "__main__":
    main()
