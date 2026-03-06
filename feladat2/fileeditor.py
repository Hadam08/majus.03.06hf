
nyelvek = []
with open("feladat2/Timeline_of_ programming_languages.txt","r",encoding="utf-8") as forrasfajl:
    with open("feladat2/masolat.txt","w",encoding="utf-8") as masolat:
        next(forrasfajl)
        next(forrasfajl)
        for sor in forrasfajl:
            adatok = sor.strip().split(';')
        
            print(f"{adatok[0]};{adatok[1]}", file=masolat)

  