#Play with string
kalimat = """Gung Yuda adalah anak yang rajin
membantu orang tua, 
Gung Yuda Anak Yang Baik"""
nama  = "Gung Yuda"
boolean = True
print(type(kalimat)) #mengetahui type data
print(nama[1]) #print huruf berdasarkan index
print(nama[1:]) #metode slicing
print(kalimat)
print(f"Nama saya adalah {nama}")  

####Data Collection####
##List##
Kumpulan = [10,20,5,True,"Ivan"] #bisa menampung berbagai type data (str,int,float,boolean)
print(Kumpulan)
Kumpulan.pop[0] #menghapus index ke 0 pake pop (di list)

#indexing list 
print(Kumpulan[1])

#mengganti isi dalam list
Kumpulan[2] = "Gung Yuda"
print(Kumpulan)

#slicing List
# [start:stop:step]
angka = [10,20,30,40,50,60,70,80,90]
print(angka[1:6:2]) # artinya, start dari index 2, dibatasi di index 6-1 (<6), loncat 2
print(angka[4:])
print(angka[:4])
print(angka[::2])
print(angka[-1])

##tuple##
koordinat = (10,5) #sifat variable nya ga bisa di ubah kayak di list
print(koordinat) #gabisa ngeprint index aja 

#Slicing Tuple
#--> kurang lebih sama kayk di list
print(angka[0:])

##Set##
set_baru = {10,20,30,40,50,60} #ga punya index, ga bisa ngeprint per index karena sifatnya abstrak (random)
set1 = {10,20,30,40,50,60}
set2 = {10,20,30,40,80,90}

#Union (gabungan) dalam tuple
uni = set1.union(set2)

#irisan 
iri = set1.intersection(set2)

##Dictionary##
# {key:nilai}
identitas = {"nama" : "Gung Yuda", "Umur":20,  "Apakah punya pacar" : False}
print(identitas)
identitas["Umur"] = 30 #ngubah value
print(identitas["nama"]) #ngeprint per index, dengan cara nyebut {key:nilai}

#Menambah data dictionary
identitas ["prestasi"] = "Maling Jambu"
print(identitas)

#mengurangi data 
del identitas ["umur"]
print (identitas) #menghapus data 

#otak atik data dictionary
daftar = {"Buku":50}
daftarbaru = int(input())

print(daftar["Buku"]) #dia print nilai dari value nya = 50
print(daftar["Buku"] + daftarbaru)

##Konversi##
Kumpulan2 = [10,20,30,40]
print(tuple(Kumpulan))
print(set(Kumpulan))
print(dict(Kumpulan))