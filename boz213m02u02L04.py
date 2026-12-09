
# m02u02L03 (Anagram)

str_1 = input("Enter the first string: ")
str_2 = input("Enter the second string: ")

# Bosluklari kaldir
str_1 = str_1.replace(" ", "")
str_2 = str_2.replace(" ", "")

# Buyuk harfe donustur
str_1 = str_1.upper()
str_2 = str_2.upper()

# Listeye donustur
list_1 = list(str_1)
list_2 = list(str_2)

# Listeleri sirala
list_1.sort()
list_2.sort()

# Liste elemanlarini birlestir
str_1 = "".join(list_1)
str_2 = "".join(list_2)

# Anagram kontrolu
if str_1 != "" and str_1 == str_2:
    print("Anagram")
else:
    print("Anagram değil...")
