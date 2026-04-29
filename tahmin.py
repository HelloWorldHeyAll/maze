import random as r
sayi=r.randint(1,100)
print('\n---SAYI TAHMİN OYUNU---\n')
while True:
    x=input('Tahminini yap!')
    if x == 'q':
        break
    try:
        tahmin=int(x)
    except ValueError:
        print('Geçerli bir sayı gir')
        continue
    if tahmin<sayi:
        print('\nDaha yüksek!')
        continue
    elif tahmin>sayi:
        print('\nDaha düşük!')
        continue
    else:
        print('\nTebrikler, bildin!')
        break