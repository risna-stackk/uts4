import bangun_datar

print("=== MENU BANGUN DATAR ===")
print("1. Persegi")
print("2. Persegi Panjang")
print("3. Segitiga")
print("4. Jajar Genjang")
print("5. Layang-layang")
print("6. Belah Ketupat")
print("7. Trapesium")
print("8. Lingkaran")
print("9. Hexagon")
print("10. Pentagon")
print("11. Keluar")

pilih = int(input("Pilih bangun datar: "))

if pilih == 1:
    s = float(input("Masukkan sisi: "))
    k, l = bangun_datar.persegi(s)
    print("Keliling persegi:", k)
    print("Luas persegi:", l)

elif pilih == 2:
    p = float(input("Masukkan panjang: "))
    l = float(input("Masukkan lebar: "))
    k, luas = bangun_datar.persegi_panjang(p, l)
    print("Keliling:", k)
    print("Luas:", luas)

elif pilih == 3:
    a = float(input("Masukkan alas: "))
    t = float(input("Masukkan tinggi: "))
    print("Luas segitiga:", bangun_datar.segitiga(a, t))

elif pilih == 4:
    a = float(input("Masukkan alas: "))
    t = float(input("Masukkan tinggi: "))
    print("Luas jajar genjang:", bangun_datar.jajar_genjang(a, t))

elif pilih == 5:
    d1 = float(input("Masukkan diagonal 1: "))
    d2 = float(input("Masukkan diagonal 2: "))
    print("Luas layang-layang:", bangun_datar.layang_layang(d1, d2))

elif pilih == 6:
    d1 = float(input("Masukkan diagonal 1: "))
    d2 = float(input("Masukkan diagonal 2: "))
    print("Luas belah ketupat:", bangun_datar.belah_ketupat(d1, d2))

elif pilih == 7:
    a = float(input("Masukkan sisi a: "))
    b = float(input("Masukkan sisi b: "))
    t = float(input("Masukkan tinggi: "))
    print("Luas trapesium:", bangun_datar.trapesium(a, b, t))

elif pilih == 8:
    r = float(input("Masukkan jari-jari: "))
    k, l = bangun_datar.lingkaran(r)
    print("Keliling lingkaran:", k)
    print("Luas lingkaran:", l)

elif pilih == 9:
    s = float(input("Masukkan sisi: "))
    print("Luas hexagon:", bangun_datar.hexagon(s))

elif pilih == 10:
    s = float(input("Masukkan sisi: "))
    print("Luas pentagon:", bangun_datar.pentagon(s))

else:
    print("Program selesai")