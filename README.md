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
    pip install beautifulsoup4 manga-ocr mdict-utils pyside6 tentoku torchvision
    ```
5.  Download and extract the contents of jitendex for Mdict from https://jitendex.org/pages/downloads.html
    move the jitendex directory into the dictionaries directory.

6. Run the program once with
    ```
    python qtmain.py
    ```
    it will take a few minutes on the first run to unpack the dictionaries and download the ocr model. It will be several GB
	
### Running it later:

Remember to source the virtual environment then run the same way as before.

## Known Issues

- Pronunciation audio does not work (not yet implemented)
- Selecting individual words leaves them selected even when selecting another one
    - This does not affect functionality in any meaningful way, but they can be deselected with right click if it's annoying.

## Credits

### Dictionary data

This project uses dictionary data from [Jitendex](https://jitendex.org), licensed under
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The app converts the original MDict
file to SQLite. The Jitendex data is **not** covered
by this project's GPL license and remains under CC BY-SA 4.0.

Jitendex includes material from:

- [JMdict](https://www.edrdg.org) dictionary data, provided by the Electronic Dictionary Research and Development Group (EDRDG)
- Example sentences from [Tatoeba](https://tatoeba.org), licensed under [CC BY 2.0 FR](https://creativecommons.org/licenses/by/2.0/fr/)
- Furigana positional data from the [JmdictFurigana](https://github.com/Doublevil/JmdictFurigana) project, licensed under CC BY-SA

Tentoku also uses JMdict (provided by EDRDG) for tokenization 

### Software

- [tentoku](https://github.com/eridgd/tentoku) (GPL-3.0-or-later)
- [manga-ocr](https://github.com/kha-white/manga-ocr) (Apache-2.0)
- [PySide6 / Qt](https://www.qt.io) (LGPL-3.0 / GPL)
- [Beautiful Soup](https://www.crummy.com/software/BeautifulSoup/) (MIT)
- [mdict-utils](https://github.com/liuyug/mdict-utils) (MIT)

Other dependencies are listed in `pyproject.toml` and retain their own licenses.
	
## License

[GPL-3.0 or later](./LICENSE) 

