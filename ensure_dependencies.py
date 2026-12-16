from os.path import isfile
from pathlib import Path
from huggingface_hub import snapshot_download
import tomllib
import mdict_utils.reader
import tentoku.build_database


config_path = Path(__file__).parent / "config.toml"

with open(config_path, "rb") as f:
    config = tomllib.load(f)


ocr_model = Path(__file__).resolve().parent / "models" / "manga-ocr-base" / "aa6573bd10b0d446cbf622e29c3e084914df9741"

def prep_jitendex():
    jitendex_base = Path(__file__).parent / "dictionaries/jitendex"
    jitendex = Path(__file__).parent / "dictionaries/jitendex/jitendex.db"
    jitendex_mdx = Path(__file__).parent / "dictionaries/jitendex/jitendex.mdx"
    jitendex_db = Path(__file__).parent / "dictionaries/jitendex/jitendex.db"
    jitendex_mdd = Path(__file__).parent / "dictionaries/jitendex/jitendex.mdd"
    if not isfile(jitendex):
        if isfile(jitendex_mdx) and isfile(jitendex_mdd) and not isfile(jitendex_db):
            mdict_utils.reader.unpack(str(jitendex_base), str(jitendex_mdd))
            mdict_utils.reader.unpack_to_db(str(jitendex_base), str(jitendex_mdx), zip=False)
        else:
            print(f"""
                  Please download and extract the contents of jitendex for MDict from https://jitendex.org/pages/downloads.html into {jitendex_base}
                  i.e. dictionaries/jitendex/ by default should have common.css jitendex.css jitendex.mdd jitendex.mdx jitendex.png.
                  """)
            return False
        
    return True


def prep_jmdict():
    jmdict = Path(__file__).parent.resolve() / "dictionaries/jmdict/jmdict.db"
    if not isfile(jmdict):
        tentoku.build_database(str(jmdict))


def prep_model():
    vocab_file = Path(__file__).parent / config["paths"]["model_base_path"] / "vocab.txt"
    pytorch_file = Path(__file__).parent / config["paths"]["model_base_path"] / "pytorch_model.bin"
    safetensors_file = Path(__file__).parent / config["paths"]["model_base_path"] / "model.safetensors" 
    if not (isfile(pytorch_file) or isfile(safetensors_file)) or not isfile(vocab_file):
        snapshot_download("kha-white/manga-ocr-base", local_dir=config["paths"]["model_base_path"])


    # snapshot_download("kha-white/manga-ocr-base", local_dir=config["paths"]["model_base_path"])

#return true as in there IS missing dependencies
def check_missing_deps():
    if not prep_jitendex():
        return True
    prep_jmdict()
    prep_model()
