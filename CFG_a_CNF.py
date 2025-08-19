import pprint
pp = pprint.PrettyPrinter(indent=4)

#Funció que afegeix un símbol incial(S_0) en el cas que el símbol inicial apareixi com a producció de un altre símbol
def afegir_prod_init(cfg):
    #Considerem la producció inicial com la primera clau del diccionari
    s = list(cfg)[0]

    #Comprovem si la producció inicial apareix en alguna producció
    t_S = any(s in produccion for producciones in cfg.values() for produccion in producciones)

    #Si la té, afegim un nou símbol S_0
    if(t_S):
        cfg = {'S_0': [[s]], **cfg}

    return cfg

#Funció que elimina les produccions nules per no terminals que no siguin els inicials, mitjançant de la creació de produccions sense aquest no terminal.
def eliminar_prod_nul(cfg):
    #Considerem la producció inicial com la primera clau del diccionari
    s = list(cfg)[0] 
    nules = set()

    #Recorrem el diccionari en busca de produccions nules
    for nt, produccions in cfg.items():

        for p in produccions[:]:
            if p == ['_'] and nt != s:
                nules.add(nt)
                produccions.remove(p)
    
    sortir = False
    while not sortir:
        sortir = True
        new_nules = set()
        for nt, produccions in cfg.items():
            new_produccions = []
            
            for p in produccions[:]:
                if any(n in p for n in nules):
                    for n in nules:
                        if n in p:
                            if len(p) == 1:
                                # Si la producció és només el símbol nul, afegeix el NT a nules
                                new_nules.add(nt)
                                sortir = False
                            else:
                                # Genera una nova producció sense el símbol nul
                                new_p = [x for x in p if x != n]
                                if new_p not in produccions:
                                    new_produccions.append(new_p)
                                    sortir = False
            produccions.extend(new_produccions)
        nules = new_nules

    return cfg

#Funció que elimina les produccions unitàries de no terminals substituïnt-les per les porduccions d'aquest no terminal
def eliminar_prod_uni(cfg):
    keys = set(cfg.keys())
    sortir = False
    while not sortir:
        sortir = True
        for nt, produccions in cfg.items():
            for p in produccions[:]:
                if len(p) == 1:
                    if p == [nt]:
                        produccions.remove(p)
                    else:
                        if "".join(p) in keys:
                            # reemplazar p por las producciones de la key. Después de añadirlos, comprobar si hay duplicados. 
                            produccions.remove(p)
                            produccions.extend(cfg["".join(p)])
                            cfg[nt] = [list(t) for t in set(tuple(x) for x in produccions)]
                            sortir = False
                                          
    return cfg

#Funció per a generar produccions unitàries terminals per a aquelles produccions híbrides o del tipus A -> bb
def prod_unitaries_terminals(cfg):
    keys = set(cfg.keys())
    term = {}
    
    for nt, produccions in list(cfg.items()):
        for p in produccions:
            if len(p) > 1:
                for i, x in enumerate(p):
                    if x not in keys:  # terminal
                        if x not in term:
                            var = f"T_{x.upper()}"
                            
                            while var in cfg:
                                var += "_"
                            term[x] = var
                            cfg[var] = [[x]]
                        p[i] = term[x]
    return cfg

# Funció per escurçar les produccions amb més de 2 no terminals
def prod_dos_no_terminals(cfg):
    nous_nts = {}
    
    for nt, produccions in cfg.items():
        noves_produccions = []
        
        for p in produccions:
            if len(p) <= 2:
                noves_produccions.append(p)
            else:
                primer = p[0]
                for i in range(1, len(p) - 1):
                    nou_nt = f"X_{''.join([primer, p[i]])}"
                    if nou_nt not in nous_nts and nou_nt not in cfg:
                        nous_nts[nou_nt] = [[primer, p[i]]]
                    primer = nou_nt
                noves_produccions.append([primer, p[-1]])
        
        cfg[nt] = noves_produccions
    
    cfg.update(nous_nts)
    return cfg

def CFG_a_CNF(cfg):
    cfg = afegir_prod_init(cfg)
    cfg = eliminar_prod_nul(cfg)
    cfg = eliminar_prod_uni(cfg)
    cfg = prod_unitaries_terminals(cfg)
    cfg = prod_dos_no_terminals(cfg)
    return cfg


def comprobar_CNF(cfg):
    keys = set(cfg.keys())
    for nt, produccions in cfg.items():
        for p in produccions:
            # CNF: A -> BC (2 no terminals) o A -> a (1 terminal)
            if len(p) == 1:
                # Ha de ser terminal 
                if "".join(p) in keys:
                    return False
            elif len(p) == 2:
                # Han de ser ambdós no terminals 
                if not p[0] in keys and p[1]not in keys:
                    return False
            else:
                # CNF no permet produccions de més de 2 símbols
                return False
    return True


cfg = {
    'S': [['A', 'S', 'B']],
    'A': [['a', 'A', 'S'], ['a'], ['_']],
    'B': [['S', 'b', 'S'], ['A'], ['b', 'b']]
}

cfg_anbm = {
    'S': [['A', 'B']],
    'A': [['a', 'A'], ['a']],
    'B': [['b', 'B'], ['b']]
}


cfg_expr = {
    'E': [['E', '+', 'T'], ['E', '-', 'T'], ['T']],
    'T': [['T', '*', 'F'], ['T', '/', 'F'], ['F']],
    'F': [['(', 'E', ')'], ['id'], ['num']]
}

cfg_palindromos = {
    'S': [['a', 'S', 'a'], ['b', 'S', 'b'], ['a'], ['b'], ['_']]
}


cnf1 = CFG_a_CNF(cfg)
print(comprobar_CNF(cnf1))
pp.pprint(cnf1)

cnf2 = CFG_a_CNF(cfg_anbm)
print(comprobar_CNF(cnf2))
pp.pprint(cnf2)

cnf3 = CFG_a_CNF(cfg_expr)
print(comprobar_CNF(cnf3))
pp.pprint(cnf3)

cnf4 = CFG_a_CNF(cfg_palindromos)
print(comprobar_CNF(cnf4))
pp.pprint(cnf4)
