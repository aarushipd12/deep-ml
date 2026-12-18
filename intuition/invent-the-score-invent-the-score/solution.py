import numpy as np

def similarity(search, doc):
    norm_search = np.linalg.norm(search)
    norm_doc = np.linalg.norm(doc)

    if norm_search == 0 or norm_doc == 0: 
        return 0
    
    return np.dot(search, doc)/ (norm_search * norm_doc)
    pass
