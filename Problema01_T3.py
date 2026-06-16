def imprimir(mat):
    for f in mat:
        print(f)
    print()

def validar(lab, res, f, c):
    if f < 0 or f >= len(lab):
        return False
    if c < 0 or c >= len(lab[0]):
        return False
    if lab[f][c] == 0:
        return False
    if res[f][c] == 1:
        return False
    return True

def laberinto(lab, res, f, c, vidas):
    if f == 0 and c == 0:
        if lab[f][c] == 'F':
            res[f][c] = 1
            imprimir(res)
            return True
        else:
            return False
    else:
        if validar(lab, res, f, c):
            nv = vidas
            if lab[f][c] == -1:
                nv -= 1
            elif lab[f][c] == -2:
                nv -= 2
            
            if nv < 1:
                return False
            
            res[f][c] = 1
            imprimir(res)
            
            if laberinto(lab, res, f+1, c, nv):
                return True
            elif laberinto(lab, res, f, c+1, nv):
                return True
            elif laberinto(lab, res, f-1, c, nv):
                return True
            elif laberinto(lab, res, f, c-1, nv):
                return True
            else:
                res[f][c] = 0
                return False
        else:
            return False

lab = [
    ['F',  1,  1,  1,  0,  1,  1,  1,  1],
    [-2,   0,  0, -1,  0,  1,  0,  1,  0],
    [ 1,   1,  0,  1,  1,  1,  0,  1,  0],
    [ 0,   1,  0, -1,  0,  0,  0, -1,  0],
    [ 1,   1,  1,  1,  1,  1,  1,  1,  0],
    [-1,   0,  0,  0,  0,  0,  0,  1,  1],
    [ 1,   1,  1,  1, -1,  1,  1,  1,  0],
    [ 1,   0,  0,  1,  0,  1,  0,  1,  0],
    ['I',  1, -1,  1,  1,  1,  0,  1,  1]
]

res = [[0 for _ in range(9)] for _ in range(9)]

print("Laberinto original:")
imprimir(lab)

if laberinto(lab, res, 8, 0, 3):
    print("Escapamos")
    print("Resultado:")
    imprimir(res)
else:
    print("SIN salida")