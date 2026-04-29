import random as r
sayi=r.randint(1,100)
print('\n---SAYI TAHMİN OYUNU---\n1 ile 100 arasında, 6 tahmin hakkın var')
hak=6
while True:
    x=input('Tahminini yap!')
    if x == 'q':
        break
    try:
        tahmin=int(x)
    except ValueError:
        print('Geçerli bir sayı gir')
        continue
    if tahmin==sayi:
        print('\nTebrikler, bildin!')
        break
    hak-=1
    if hak == 0:
        print(f'Hakların doldu, kaybettin! Doğru cevap {sayi} olmalıydı')
        break
    elif tahmin<sayi:
        print(f'\nDaha yüksek! ({hak} tahmin hakkın kaldı)')
        continue
    elif tahmin>sayi:
        print(f'\nDaha düşük! ({hak} tahmin hakkın kaldı)')
        continue