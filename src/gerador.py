import sys
#   parse_grid(path)     → N, regions: dict{id → [(i,j)]}
def parse_grid(path):
    with open(path, 'r') as f:  
        lines = [line.strip() for line in f.readlines()]  
        N = len(lines)
    regions = {}
    for i, line in enumerate(lines):
        values = list(map(int, line.split()))  
        for j, val in enumerate(values):
            if not (1 <= val <= N):  
                continue
            region_id = val  
            if region_id not in regions:
                regions[region_id] = []
            regions[region_id].append((i+1, j+1))  
    return N, regions


#   var(i, j, N)         → inteiro DIMACS
def var(i,j,N):
    return N*(i-1) + j


# clauses_A(N)         → at-least-one coluna (âncora)
def clauses_A(N):
    clause_j = []
    for j in range(1, N+1):
        clause_i = []
        for i in range(1, N+1):
            clause_i.append(var(i,j,N))
        clause_j.append(clause_i)
    return clause_j

#  clauses_B(N)         → at-most-one linha
def clauses_B(N):
    clause_i = []
    for i in range(1,N+1):
        clause_j = []
        for j in range(1,N):
            for jl in range(j+1,N+1):
                clause_j.append([-var(i,j,N),-var(i,jl,N)])
        clause_i.extend(clause_j)
    return clause_i

#  clauses_C(N)         → at-most-one coluna
def clauses_C(N):
    clause_j = []
    for j in range(1,N+1):
        clause_i = []
        for i in range(1,N):
            for il in range(i+1,N+1):
                clause_i.append([-var(i,j,N),-var(il,j,N)])
        clause_j.extend(clause_i)
    return clause_j

#  clauses_D(regions,N)   → at-most-one region
def clauses_D(regions,N):
    clause_r = []
    for id in regions:  
        clause_id = []
        for v in range(0,len(regions[id])-1):
            i, j = regions[id][v]
            for vl in range(v+1,len(regions[id])):
                i2, j2 = regions[id][vl]
                clause_id.append([-var(i,j,N),-var(i2,j2,N)])
        clause_r.extend(clause_id)
    return clause_r

#  clauses_E(N)         → não-adjacência (king)
def clauses_E(N):
    clause_e = []
    for i in range(1,N+1):
        clause_k = []
        if i < N:
            ir = i + 1
        else:
            ir = 0
        for j in range(1,N+1):
            if ir != 0:
                clause_k.append([-var(i,j,N),-var(ir,j,N)])
            if j > 1 and ir != 0:
                jl = j -1
                clause_k.append([-var(i,j,N),-var(ir,jl,N)])
            if j < N:
                jr = j + 1
                clause_k.append([-var(i,j,N),-var(i,jr,N)])
                if ir != 0:
                    clause_k.append([-var(i,j,N),-var(ir,jr,N)])
        clause_e.extend(clause_k)
    return clause_e

#  emit_dimacs(N, clauses)  → imprime header + cláusulas
def emit_dimacs(N, clauses):
    print("p cnf", N*N, len(clauses))
    for clause in clauses:
        print(*clause,0)

#  main()               → lê arquivo, chama tudo, emite
def main():
    N, regions = parse_grid(sys.argv[1])
    clauses = []
    clauses = clauses_A(N) + clauses_B(N) + clauses_C(N) + clauses_D(regions, N) + clauses_E(N)
    emit_dimacs(N, clauses)

if __name__ == '__main__':
    main()

