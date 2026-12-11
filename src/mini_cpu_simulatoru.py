# Mini CPU Akümülatör Simülatörü


# Kodun Desteklediği CPU Komutları
komutlar = ["LOAD", "ADD", "SUB", "MUL", "HALT"]

"""girilen metnin geçerliliğini kontrol edelim"""
def komutDogruMu(metin):
  girilenKomut = metin.split()
  if(len(girilenKomut) == 0):
    return False
  if(girilenKomut[0] not in komutlar):
    return False
  # "HALT" komutu programı sonlandırır. Yani sayı almaz!
  if(girilenKomut[0] == "HALT"):
    return len(girilenKomut) == 1
  if(len(girilenKomut) != 2):
    return False
  # metnin kelime sayısını kontrol eden kod
  try:
    int(girilenKomut[1])
  except ValueError:
    return False
  return True


"""Girilen Komutları Bir Liste İçinde Tutan ve 'HALT' girilince programı sonlandıran kod"""
def komutlariAl():
  girilenKomutlar = []
  print("Komutları tek tek girin: LOAD (sayi), ADD (sayi), SUB (sayi), MUL (sayi), HALT")
  while 1:
    metin = input(f"komut {len(girilenKomutlar) +1}: ").strip().upper()
    if not komutDogruMu(metin):
      print("gecersiz komut!")
      continue
    girilenKomutlar.append(metin)
    if metin == "HALT":
      break
  return girilenKomutlar

"""Makine Döngüsü"""
def makineDongusu(girilenKomutlar):
  programSayaci = 0
  akumulator = 0
  calismaDurumu = True

  print("\n\t\tSimülasyon Başlıyor\n")
  # 1) FETCH
  while calismaDurumu and programSayaci < len(girilenKomutlar):
    komutYazmaci = girilenKomutlar[programSayaci]
    print(f"komut {programSayaci + 1} --> {komutYazmaci}")
    
  # 2) DECODE
    komutuParcala = komutYazmaci.split(" ")
    islem = komutuParcala[0]
    if islem == "HALT":
      print(f"İşlem: {islem}")
    else:
      sayiDegeri = int(komutuParcala[1])  # str -> int dönüşümü
      print(f"İşlem: {islem}  sayı: {sayiDegeri}")

  # 3) EXECUTE
    if islem == "LOAD":
      akumulator = sayiDegeri
    elif islem == "ADD":
      akumulator = akumulator + sayiDegeri
    elif islem == "SUB":
      akumulator = akumulator - sayiDegeri
    elif islem == "MUL":
      akumulator = akumulator * sayiDegeri
    elif islem == "HALT":
      calismaDurumu = False
    

    # Adım sonu durum raporu
    print(f"Program sayacı: {programSayaci} | Akümülatör: {akumulator}\n")
    programSayaci += 1
  print(f"\n\tPROGRAM DURDU. Son akümülatör değeri: {akumulator}\n\n")

def main():
    girilenKomutlar = komutlariAl()
    makineDongusu(girilenKomutlar)

if __name__ == "__main__":
    main()
