# Kirinuki

Uses manga-ocr to extract japanese text from a region on the screen and provide a dictionary entry.

**Requires a wlroots-based Wayland compositor**

## Requirements/dependencies

Tested on Python 3.13

### System packages

- slurp
- grim

### Python dependencies

- beautifulsoup4
- manga-ocr
- mdict-utils
- pyside6
- tentoku
- torchvision

### Other

- jitendex for Mdict
- jmdict

## Install

1. Install slurp and grim using your distro's package manager

2. Clone the repo into desired location and cd into it

3. Initialize a python virtual environment and source it 
    ```
    python -m venv .venv
    source .venv/bin/activate
    ```
4. Install python dependencies with pip
    ```
    pip install bs4 manga-ocr mdict-utils pyside6 tentoku torchvision
    ```
5.  Download and extract the contents of jitendex for Mdict from https://jitendex.org/pages/downloads.html
    move the jitendex directory into the dictionaries directory.

6. Run the program once with
    ```
    python qtmain.py
    ```
    it will take a few minutes on the first run to unpack the dictionaries and download the ocr model, it will be several GB
	
### Running it later:

Remember to source the virtual environment then run the same way as before.

	

