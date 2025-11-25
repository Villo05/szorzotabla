import feladatok

"""n oszlopa, m sora nxm matrix"""

""""matrix= [
    [1,2,3,4],
    [11,12,13,14],
    [21,22,23,24]
]"""

"""print(matrix[0])
print(matrix[0][0])
print(matrix[2][3])"""
#print(matrix[len(matrix)-1][len(matrix[len(matrix)-1]   )-1])

"""Írd ki a mátrix elemeit egymás alá rendezve"""

"""def kiir(matrix=[]):
    i=0
    while i<len(matrix):
        #print(matrix[i])
        j=0
        while j<len(matrix[i]):
            print(f"{matrix[i][j]:>3}",end=" ")
            j+=1
        i+=1
        print("\n")"""

szorzotabla=feladatok.szorzotabla_generator()
feladatok.kiir()

"""szorzótábla értékeit tárold el matrixba és írd is ki
írj függvényt, ami eltárolja egy mártrixban a szorzótábla értékeit és visszatér a szorzótábla matrisszal
irasd ki a kiir metodusunkkal"""