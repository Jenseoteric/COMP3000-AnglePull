
#anchor profiles measuring instrument


import numpy as np
from scipy.stats import spearmanr
from anglepull.measure.profiles import (bootstrap_interval, cosine_profile, profile_similarity)


#this scales each row to have a length of 1
#then their cosine similarity is derived from the the dot product of two rows 
def unit_length(vectors):
    
    norms = np.linalg.norm(vectors, axis=-1, keepdims=True)
    return vectors / norms



def cosine_profile(target_vector, anchor_vectors):
    
    #anchors cosine similarity:
    #target_vector   shape (D,)
    #anchor_vectors  shape (K, D)
    #returns         shape (K,)  one similarity per anchor
    
    target = unit_length(target_vector)
    anchors = unit_length(anchor_vectors)
    return anchors @ target


def profile_similarity(profile_a, profile_b):
    #spearman rank correlation between -1 to +1 (2)profiles
    rho, _ = spearmanr(profile_a, profile_b)
    return float(rho)

#def bootstrap_interval(profile_a, profile_b, n_samples, seed):

#todo:
#very very unfinished script
