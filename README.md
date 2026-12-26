<div align="center">

# Cryptography Lab

**Sonlu cisim aritmetiği, S-kutusu oluşturma ve DDT/LAT analizi**

GF(2^m) üzerinde polinom ve matris işlemleri yapan, polinomların indirgenemezliğini Rabin testiyle sınayan,
kullanıcının yazdığı fonksiyondan S-kutusu üretip bu kutunun diferansiyel ve doğrusal kriptanalize karşı
dayanıklılığını ölçen bir masaüstü uygulaması.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Bağımlılık](https://img.shields.io/badge/ba%C4%9F%C4%B1ml%C4%B1l%C4%B1k-yok%20(standart%20k%C3%BCt%C3%BCphane)-blue)
![Testler](https://img.shields.io/badge/testler-56-success)

<img src="docs/screenshots/s-kutusu.png" alt="S-kutusu sekmesi: S(x) = x^-1 tablosu ve bit şeması" width="900">

</div>

---

### Proje hakkında

Blok şifrelerin doğrusal olmayan tek parçası S-kutusudur ve şifrenin gücü büyük ölçüde ona bağlıdır.
Uygulama bu zinciri baştan sona kurar: önce bir polinomun cisim tanımlayıp tanımlamadığını sınar, o cisimde
aritmetik yapar, kullanıcının yazdığı ifadeden (örneğin `x^-1`, `x^3`, `2x^-1 + 1`) S-kutusunu üretir ve
kutunun fark ve doğrusal yaklaşım tablolarını çıkarır.

Akış: **polinom → Rabin testi → cisim → çarpım → S-kutusu → DDT ve LAT**

Her sekme sonucu gösterirken nasıl bulunduğunu da gösterir: bir tablo hücresine tıklandığında o değeri
oluşturan adımlar yan tabloda listelenir.

### Özellikler

- **GF(2^m) elemanları:** üreteç, her elemanın üreteç kuvveti ve tersi; polinomun ilkel olup olmadığı
- **Eleman çarpımı:** kaydır ve topla yöntemi, her biti adım adım
- **Matris çarpımı:** GF(2^m) üzerinde satır × sütun, her hücrenin hesabı adım adım
- **Rabin indirgenemezlik testi:** indirgenebilir polinomun çarpanlarını da gösterir, 256. dereceye kadar
- **S-kutusu:** `+ - * ^`, negatif üs, `ters(...)`, üreteç `g` ve parantez destekleyen ifade çözümleyici; birebirlik kontrolü
- **DDT ve LAT:** en büyük değer, en olası fark olasılığı ve doğrusalsızlık; renkli ısı tablosu
- **S-kutusu karşılaştırma:** en fazla 8 fonksiyonun kutusunu yan yana ölçer, en dayanıklısını gösterir
- **Hazır polinom listesi:** seçilen m için bütün indirgenemez polinomlar; GF(2³) ve GF(2⁴) tek tıkla açılır
- **Türkçe ve İngilizce arayüz:** dil, girdiler kaybolmadan değiştirilir
- **Yeni başlayanlar için:** başlangıç sekmesi, sözlük, basit anlatım ve adım adım gösterme
- **Bağımlılıksız:** yalnızca Python standart kütüphanesi ve Tkinter

### Ekran görüntüleri

| Fark dağılım tablosu (DDT) | Doğrusal yaklaşım tablosu (LAT) |
|---|---|
| <img src="docs/screenshots/ddt.png" alt="DDT sekmesi" width="440"> | <img src="docs/screenshots/lat.png" alt="LAT sekmesi" width="440"> |

| Rabin testi | S-kutusu karşılaştırma |
|---|---|
| <img src="docs/screenshots/rabin.png" alt="Rabin testi: x^4+x^2+1 indirgenebilir" width="440"> | <img src="docs/screenshots/karsilastirma.png" alt="Karşılaştırma sekmesi" width="440"> |

| Başlangıç sekmesi |
|---|
| <img src="docs/screenshots/baslangic.png" alt="Başlangıç sekmesi: adımlar ve sözlük" width="440"> |

### Matematiksel ve teknik kapsam

**Polinom gösterimi.** Katsayılar 0 ya da 1 olduğundan her polinom bir bit dizisidir: x³+x+1 → `1011`.
Toplama ve çıkarma XOR'dur, çarpım kaydır ve topla ile yapılır, indirgeme cisim polinomuna göre mod alınarak.

**Cisim.** Elemanlar derecesi m'den küçük 2^m polinomdur. Sıfır dışındaki her elemanın tersi
a⁻¹ = a^(2^m − 2) ile bulunur. 0'ın tersi tanımsızdır; S-kutusunun her girişe bir çıkış vermesi için
AES'teki gibi 0 kabul edilir.

**Rabin testi.** n. dereceden f indirgenemezdir ancak ve ancak n'nin her asal böleni q için
obeb(f, x^(2^(n/q)) + x) = 1 ve x^(2^n) ≡ x (mod f) ise. Bölenleri tek tek denemeye gerek kalmadığı için
büyük dereceli polinomlarda da hızlı çalışır.

**DDT.** DDT[Δx][Δy] = S(x) ⊕ S(x ⊕ Δx) = Δy eşitliğini sağlayan x sayısı. Δx = 0 satırı dışındaki en
büyük değer ne kadar küçükse kutu diferansiyel kriptanalize o kadar dayanıklıdır.

**LAT.** LAT[a][b] = (a·x = b·S(x) eşitliğini sağlayan x sayısı) − N/2. Her hücreyi tek tek saymak N³ işlem
gerektirir; uygulama her sütunu hızlı Walsh-Hadamard dönüşümüyle N·log N işlemde hesaplar.
Doğrusalsızlık = N/2 − en büyük |LAT|.

Örnek sonuçlar:

| Cisim | S(x) | En büyük DDT | Doğrusalsızlık |
|---|---|---|---|
| GF(2⁴), x⁴+x+1 | x⁻¹ | 4 | 4 |
| GF(2⁸), AES polinomu | x⁻¹ | 4 | 112 |

DDT ve LAT 2^m × 2^m boyutunda olduğundan m en fazla 10'dur; daha büyük bir değer açık bir hata mesajıyla reddedilir.

### Kullanılan teknolojiler

- Python 3.10+
- Tkinter / ttk (arayüz)
- unittest (testler)

### Kurulum ve çalıştırma

Python 3.10 veya üzeri yeterlidir; paket kurulumu gerekmez.

```bash
git clone https://github.com/HalittBulut/cryptography-lab.git
cd cryptography-lab
python app.py
```

Windows'ta `calistir.bat` dosyasına çift tıklamak da yeterlidir.

Tek bir algoritmayı küçük bir örnekle komut satırında çalıştırmak için:

```bash
python -m algoritmalar.rabin    # cisim, carpim, matris, sbox, ddt, lat, karsilastir
```

### Testler

```bash
python -m unittest discover -s testler -t .
```

56 test; şunları kapsar:

- Cisim üretimi, ters ve çarpım; hatalı ve sınır dışı girdilerin reddedilmesi
- Matris çarpımı ve AES MixColumns örneği (`DB 13 53 45` → `8E 4D A1 BC`)
- S-kutusu ifade çözümleyicisi: aynı fonksiyonun farklı yazımları aynı tabloyu vermeli
- Walsh-Hadamard ile hesaplanan LAT'ın hücre hücre sayımla aynı çıkması
- PRESENT şifresinin S-kutusu ve AES cismindeki ters alma için bilinen değerler
- Arayüz metinlerinin İngilizce karşılıklarının eksiksiz olması
- Arayüz: her sekmenin farklı cisimlerde hatasız açılması, hata durumları ve hatalı girdiden sonra eski tablolara tıklamanın programı çökertmemesi

### Proje yapısı

```
cryptography-lab/
├── app.py                  # giriş noktası
├── calistir.bat            # Windows'ta çift tıkla çalıştırma
├── algoritmalar/           # bütün hesaplar (arayüzden bağımsız)
│   ├── polinom.py          # polinom okuma, mod, bölme, obeb
│   ├── cisim.py            # GF(2^m), üreteç, ters
│   ├── carpim.py           # eleman çarpımı
│   ├── matris.py           # matris çarpımı
│   ├── rabin.py            # Rabin indirgenemezlik testi
│   ├── sbox.py             # ifade çözümleyici ve S-kutusu
│   ├── ddt.py              # fark dağılım tablosu
│   ├── lat.py              # doğrusal yaklaşım tablosu, Walsh-Hadamard
│   └── karsilastir.py      # S-kutularını yan yana ölçme
├── arayuz/                 # Tkinter sekmeleri; yalnızca algoritmaları çağırıp sonucu gösterir
├── testler/                # unittest testleri
└── docs/screenshots/       # README görselleri
```

### Katkıda bulunanlar

Bu proje, ders kapsamında [A grubunun Java](https://github.com/mkurtpehlivanoglu/kou-infosec-crypto/tree/kriptografi_a_grubu) ve [B grubunun Python](https://github.com/mkurtpehlivanoglu/kou-infosec-crypto/tree/grup-b) ile
yazdığı çalışmaların tek bir Python projesinde ve ortak bir arayüzde birleştirilmiş halidir.

Birleştirme ve geliştirme: **Halit Bulut** ([@HalittBulut](https://github.com/HalittBulut)).
