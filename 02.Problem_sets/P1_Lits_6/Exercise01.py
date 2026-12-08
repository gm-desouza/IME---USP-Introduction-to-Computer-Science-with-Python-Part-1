# Removing repited elements

def remove_repetidos(lista):
    nlist = []
    for crt in lista:
        if crt not in nlist:
            nlist.append(crt)        
    nlist = sorted(nlist)
    return nlist
            
    
    
    
    
    
