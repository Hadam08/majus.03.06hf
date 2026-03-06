
nyelvek = []
with open("feladat1/Timeline_of_ programming_languages.txt",encoding="UTF-8") as forrasfajl:
    next(forrasfajl)
    next(forrasfajl)
    for sor in forrasfajl:
        adatok = sor.strip().split(';')
        nyelv = {"ev":int(adatok[0]),"nyelv": adatok[1], "keresztnev":adatok[2],"vezeteknev":adatok[3]}
        nyelvek.append(nyelv)
print(f"{nyelvek=}")
  

    
    