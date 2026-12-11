# BLM101_25360859083_EmirhanYaprak

# Mini CPU Akümülatör Simülatörü
 
**Makine Döngüsü ve Akümülatör (Accumulator) CPU Simülatörü** — BLM101 / Bilgisayar Mühendisliğine Giriş dönem projesi.
 
Bu proje, **tek yazmaçlı (akümülatör tabanlı)** basit bir işlemciyi Python ile simüle eder. Kullanıcının girdiği komutlar, bir `while` döngüsü içinde **Fetch (Getir) → Decode (Çöz) → Execute (Yürüt)** makine döngüsüyle adım adım çalıştırılır. Her adımın sonunda **Program Sayacı (PC)** ve **Akümülatör (ACC)** değeri ekrana yazdırılır.
 
> **Kitap referansı:** Bilgisayar Bilimine Giriş (12. Baskı), Chapter 2 — 2.1 Computer Architecture, 2.3 Program Execution: Fetch, Decode, Execute
 
## İçindekiler
 
- [Temel Kavramlar](#temel-kavramlar)
- [Desteklenen Komutlar](#desteklenen-komutlar)
- [Kurulum ve Çalıştırma](#kurulum-ve-çalıştırma)
- [Örnek Çalıştırma](#örnek-çalıştırma)
- [Kodun Çalışma Mantığı](#kodun-çalışma-mantığı)
- [Hata Kontrolü](#hata-kontrolü)
- [Proje Dosyaları](#proje-dosyaları)
- [Sunum](#sunum)
- [Kaynaklar](#kaynaklar)
- [Hazırlayan](#hazırlayan)
 
## Temel Kavramlar
 
| Kavram | Açıklama | Koddaki karşılığı |
|---|---|---|
| **PC (Program Counter / Program Sayacı)** | Sıradaki komutun yerini gösterir. | `programSayaci` |
| **IR (Instruction Register / Komut Yazmacı)** | O anda işlenen komutu tutar. | `komutYazmaci` |
| **ACC (Accumulator / Akümülatör)** | Aritmetik işlemlerin yapıldığı ve sonucun tutulduğu tek ana yazmaçtır. | `akumulator` |
 
### Makine Döngüsü
 
CPU, her komut için aynı üç adımı tekrarlar:
 
1. **Fetch (Getir):** PC'nin gösterdiği komut alınır ve komut yazmacına (IR) yerleştirilir.
2. **Decode (Çöz):** Komut, işlem adı (opcode) ve sayı (operand) olarak ayrıştırılır.
3. **Execute (Yürüt):** Çözülen işlem akümülatör üzerinde uygulanır.
 
```
   ┌──────────┐     ┌──────────┐     ┌───────────┐
   │  FETCH   │ ──► │  DECODE  │ ──► │  EXECUTE  │ ──┐
   └──────────┘     └──────────┘     └───────────┘   │
         ▲                                            │
         └────────────── (HALT gelene kadar) ─────────┘
```
 
## Desteklenen Komutlar
 
| Komut | Açıklama |
|---|---|
| `LOAD X` | Akümülatöre `X` sayısını yükler. |
| `ADD X` | Akümülatöre `X` sayısını ekler. |
| `SUB X` | Akümülatörden `X` sayısını çıkarır. |
| `MUL X` | Akümülatördeki sayıyı `X` ile çarpar. |
| `HALT` | Programı durdurur (sayı almaz). |
 
`X`, tam sayı olmalıdır. Komutlar büyük/küçük harfe duyarlı değildir (`load 10` ve `LOAD 10` aynıdır).
 
## Kurulum ve Çalıştırma
 
**Gereksinimler:** Python 3.x (harici kütüphane gerekmez)
 
```bash
# Depoyu klonlayın
git clone https://github.com/<kullanici-adi>/<depo-adi>.git
cd <depo-adi>
 
# Programı çalıştırın
python cpu_simulator.py
```
 
> `cpu_simulator.py` yerine kendi dosya adınızı yazın.
 
## Örnek Çalıştırma
 
Program önce komutları tek tek ister. Son komut olarak `HALT` girilmelidir; `HALT` girildiğinde komut alma biter ve simülasyon başlar.
 
```
Komutları tek tek girin: LOAD (sayi), ADD (sayi), SUB (sayi), MUL (sayi), HALT
komut 1: LOAD 10
komut 2: ADD 5
komut 3: SUB 3
komut 4: HALT
 
		Simülasyon Başlıyor
 
komut 1 --> LOAD 10
İşlem: LOAD  sayı: 10
Program sayacı: 0 | Akümülatör: 10
 
komut 2 --> ADD 5
İşlem: ADD  sayı: 5
Program sayacı: 1 | Akümülatör: 15
 
komut 3 --> SUB 3
İşlem: SUB  sayı: 3
Program sayacı: 2 | Akümülatör: 12
 
komut 4 --> HALT
İşlem: HALT
Program sayacı: 3 | Akümülatör: 12
 
 
	PROGRAM DURDU. Son akümülatör değeri: 12
```
 
## Kodun Çalışma Mantığı
 
Program üç ana fonksiyondan oluşur:
 
| Fonksiyon | Görevi |
|---|---|
| `komutDogruMu(metin)` | Girilen komutun geçerli olup olmadığını kontrol eder. |
| `komutlariAl()` | Kullanıcıdan komutları tek tek alır ve bir listede tutar; `HALT` girilince durur. |
| `makineDongusu(girilenKomutlar)` | `while` döngüsü içinde Fetch → Decode → Execute adımlarını çalıştırır. |
 
`makineDongusu` içinde her adım şöyle işler:
 
1. **Fetch:** `programSayaci` ile listeden sıradaki komut alınır ve `komutYazmaci` değişkenine yazılır.
2. **Decode:** Komut `split` ile işlem adına ve sayıya ayrılır; sayı `str` → `int` dönüştürülür.
3. **Execute:** İşleme göre `akumulator` güncellenir (`LOAD`, `ADD`, `SUB`, `MUL`). `HALT` gelirse `calismaDurumu` `False` olur ve döngü biter.
4. **Durum raporu:** O adımın sonunda `Program sayacı: N | Akümülatör: M` şeklinde ekrana yazdırılır. Ardından PC bir artırılır.
 
PC, simülatörde **0'dan** başlar ve komut sırasını gösterir. Döngü, `HALT` komutu işlendiğinde veya komut listesi bittiğinde sona erer.
 
## Hata Kontrolü
 
Geçersiz bir giriş yapıldığında program `gecersiz komut!` yazar ve aynı komutu yeniden ister. Aşağıdaki durumlar geçersiz sayılır:
 
- Boş giriş
- Desteklenmeyen bir komut (ör. `DIV 4`)
- `LOAD`, `ADD`, `SUB`, `MUL` komutlarında sayının eksik olması veya tam sayı olmaması (ör. `ADD` veya `ADD abc`)
- `HALT` komutundan sonra sayı yazılması (ör. `HALT 5`)
 
## Proje Dosyaları
 
```
├── cpu_simulator.py        # Simülatör kodu
├── sunum.pdf               # Proje sunumu
└── README.md               # Bu dosya
```
 
> Kod dosyasının adını kendi deponuza göre güncelleyin.
 
## Sunum
 
Projenin sunumu [`sunum.pdf`](sunum.pdf) dosyasındadır. Sunumda şu konular işlenmiştir:
 
- 2.1 Bilgisayar Mimarisi: CPU temelleri (aritmetik/lojik birim, kontrol birimi, kayıt birimi) ve depolanan program kavramı
- Program sayacı, komut yazmacı ve akümülatör
- 2.2 Programın çalıştırılması: Fetch, Decode, Execute adımları ve örnek bir program üzerinde makine döngüsü
 
## Kaynaklar
 
- Bilgisayar Bilimine Giriş, 12. Baskı
- [Runestone Academy — Computer Architecture: The Machine Cycle](https://runestone.academy/ns/books/published/welcomecs2/computer-architecture_themachine-cycle.html)
- [Vikipedi — Program sayacı](https://tr.wikipedia.org/wiki/Program_sayac%C4%B1)
 
## Hazırlayan
 
**Emirhan Yaprak** — Bilgisayar Mühendisliği, Bursa Teknik Üniversitesi
 
*Ders: BLM101 — Bilgisayar Mühendisliğine Giriş*
