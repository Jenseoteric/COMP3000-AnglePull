

import yaml

from paths import SLICE_CONFIGS




def load_yaml(path):
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


#loadslicetable
#read every slices yaml into dict
def load_slice_table():
    table = {}
    
    for path in sorted(SLICE_CONFIGS.glob("*.yaml")):
        
        settings = load_yaml(path)
        defaults = settings.get("defaults", {})
        
        for entry in settings["slices"]:
            
            info = dict(defaults)       
            info.update(entry)             
            info["source"] = settings["source"]
            table[info["id"]] = info
            
    return table