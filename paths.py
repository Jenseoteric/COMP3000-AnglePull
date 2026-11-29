#directories folder other important files etc this uses

#this exists because the project is currently skeletal and is 100% prone to heavy changes repeatedly 
#in the skeleton, path / folder names syntax etc. all very early dev

from pathlib import Path






ROOT = Path(__file__).resolve().parents[2]

CONFIGS = ROOT / "configs"




CONFIGS = ROOT / "configs"
SLICE_CONFIGS = CONFIGS / "slices"
EXPERIMENT_CONFIGS = CONFIGS / "experiments"

DATA = ROOT / "data"
RAW = DATA / "raw"
PROCESSED = DATA / "processed"
SLICES_DIR = PROCESSED / "slices"
HISTWORDS_RAW = RAW / "histwords"

RUNS = ROOT / "runs"


                                        
                                        
                                        

