import math

def persegi(sisi):
    keliling = 4 * sisi
    luas = sisi * sisi
    return keliling, luas

def persegi_panjang(panjang, lebar):
    keliling = 2 * (panjang + lebar)
    luas = panjang * lebar
    return keliling, luas

def segitiga(alas, tinggi):
    luas = 0.5 * alas * tinggi
    return luas

def jajar_genjang(alas, tinggi):
    luas = alas * tinggi
    return luas

def layang_layang(d1, d2):
    luas = 0.5 * d1 * d2
    return luas

def belah_ketupat(d1, d2):
    luas = 0.5 * d1 * d2
    return luas

def trapesium(a, b, tinggi):
    luas = 0.5 * (a + b) * tinggi
    return luas

def lingkaran(r):
    keliling = 2 * math.pi * r
    luas = math.pi * r * r
    return keliling, luas

def hexagon(sisi):
    luas = (3 * math.sqrt(3) / 2) * sisi * sisi
    return luas

def pentagon(sisi):
    luas = (1/4) * math.sqrt(5 * (5 + 2 * math.sqrt(5))) * sisi * sisi
    return luas