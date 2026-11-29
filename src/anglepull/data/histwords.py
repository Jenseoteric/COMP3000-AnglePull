#https://github.com/williamleif/histwords/tree/master
#^source

import pickle

import numpy as np


def read_vocab_pickle(path):
    #read HistWords vocab pkl file
    #return string list
    
    with open(path, "rb") as f:
        words = pickle.load(f)
        #unfinished
    


def load_histwords_decade(sgns_dir, decade):
    
    
    words = read_vocab_pickle(sgns_dir / f"{decade}-vocab.pkl")
    vectors = np.load(sgns_dir / f"{decade}-w.npy")


    #TODO
    #filter out/remove words which vector gives all 0s meaning none exist in this set/decade