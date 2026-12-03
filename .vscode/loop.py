# Looping while
Putaran = 0
while(Putaran < 10):
    print("Putaran ke-", Putaran)
    Putaran = Putaran + 1 

print("Selesai!")

#looping for
kuah = ["soto", "rawon", "mie ayam"]
for makanan in kuah:
    print("saya suka makan", makanan)

#Looping Nested Loop
i = 2
while i < 100:
    j = 2
    while j <= (i / j):
        if not (i % j):
            break
        j = j + 1

    if j > (i / j):
        print(i, "is prime")

    i = i + 1

print("Kelar Bre")

