
#applies and processes context for input/output data
#this involves language period source and origin
#
#
#
#in core.py in /anglepull/ (name TBA) this is written as a class ('Slice') 

#languages   (inprogress):    en, de, jp, fr
#period:     decade from which the text came from
#source:     
#origin:     if the text is native written or translated by human or machine


import json

import numpy as np

from config import load_slice_table
from anglepull.data.histwords import load_histwords_decade
#https://github.com/williamleif/histwords/tree/master
from paths import ROOT, SLICES_DIR


#this will use a standardised slice format as previously mentioned (if this turns out to be the right call, possibly subject to change)
#writes a slice to /data/processed/slices/
def save_slice(slice_id, words, vectors, info):
    
    folder =  SLICES_DIR / slice_id 
    folder.mkdir(parents=True, exist_ok=True)

    with open(folder / "words.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(words))
        
    np.save(folder / "vectors.npy", vectors.astype(np.float32))
    with open(folder / "info.json", "w", encoding = "utf-8") as f:
        json.dump(info, f, indent=2, ensure_ascii=False)

    print(f"  saved slice {slice_id}: {len(words)} words")


#load func

def load_slice(slice_id):

    folder = SLICES_DIR / slice_id
    

    if not folder.exists():
        raise FileNotFoundError(
            f"Slice '{slice_id}' has not been prepared. "
            f"Run `make slices` (or `make demo-data` for demo slices)."
        )
    with open(folder / "words.txt", "r", encoding="utf-8") as f:
        words = f.read().split("\n")
    vectors = np.load(folder / "vectors.npy")
    
    
    with open(folder / "info.json", "r", encoding="utf-8") as f:
        info = json.load(f)
    return words, vectors, info


#TODO: 
#clean up slices with casing, vocab limits



#this is a builder which exists per source. Currently only testing for histwords
def build_histwords_slice(info):
    
    sgns_dir = ROOT /  info["raw_dir"]
    return load_histwords_decade(sgns_dir, info["decade"])



#def build_slice(source):
    #this will be to prepare slices listed for source
    