
szodb= 0
maganhangzok = ["a","á","e","é","i","í","o","ó","ö","ő","u","ú","ü","ű"]
maganhangzokdb = 0
betudb = 0
with open("feladat1/Rilke_A_parduc.txt",encoding="UTF-8") as forrasfajl:
    for sor in forrasfajl:
        szavak = sor.strip().split()
        szavak_szama = len(szavak)
        szodb += szavak_szama
        for szo in szavak:
         for betu in szo.lower():
            if betu in maganhangzok:
               maganhangzokdb += 1
         for betu in szo:
            betudb += 1


print(f'ennyi szóból áll a vers: {szodb} szó')
print(f'ennyi betűből áll a vers: {betudb} betű')
print(f"ennyi magánhangzó van a versben: {maganhangzokdb} db")

  


  