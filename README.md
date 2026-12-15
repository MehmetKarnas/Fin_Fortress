# FinFortress: Enflasyon Savunması

Birikimin alım gücünü görünür kılan, oyunlaştırılmış bir tasarruf uygulaması prototipi. Galatasaray Üniversitesi Finansal Okuryazarlık dersi için iki kişilik proje olarak hazırlandı.

*A gamified savings prototype (in Turkish) that shows how inflation erodes purchasing power, using Turkish data for November 2025 – November 2026.*

| Nakitte | Kalkan | Dağıtılmış | Akademi |
|---|---|---|---|
| ![Çatlamış kale](docs/nakit.png) | ![Kalkan ekranı](docs/kalkan.png) | ![Sağlam kale](docs/kale.png) | ![Quiz](docs/akademi.png) |

## Çalıştırma

`index.html` dosyasını indirip tarayıcıda aç. Kurulum ve internet gerekmez.

## Ne yapıyor?

- **Fırtına:** Seçilen süre kadar enflasyonu uygular; nominal bakiye ile reel alım gücünü karşılaştırır.
- **Kalkan:** Birikimi nakit, mevduat, para piyasası fonu ve altın arasında dağıtır.
- **Puan:** Tutara değil davranışa göre verilir.
- **Akademi:** 5 soruluk quiz; 4 doğru yanıt ek dersleri açar.

## Model

- Reel getiri (Fisher): `(1 + net getiri) / (1 + enflasyon) - 1`
- Kalkan gücü: `portföyün net getirisi / enflasyon` (0–100 arasında sınırlı)
- Mevduat ve fon getirisinden %17,5 stopaj düşülür (kapatılabilir).

10.000 ₺ için 12 ay sonundaki alım gücü:

| Araç | Brüt getiri | Reel değer | Reel getiri |
|---|---|---|---|
| Nakit | %0 | 7.688 ₺ | −%23,1 |
| Altın | %9,6 | 8.426 ₺ | −%15,7 |
| Vadeli mevduat | %32,9 | 9.772 ₺ | −%2,3 |
| Para piyasası fonu | %44,6 | 10.517 ₺ | +%5,2 |

**Veri:** Enflasyon (%30,08) TÜİK Kasım 2026 TÜFE bülteninden. Mevduat ve altın, TÜİK'in aynı aya ait reel getiri oranlarından nominale çevrildi. Fon getirisi, TEFAS verisiyle hesaplanan kategori medyanı (yatirimci.ai, 8 Aralık 2026).

## Sınırlar

- Varsayılan senaryo tek bir yılı kullanır; getiriler aya eşit yayılır, oynaklık simüle edilmez.
- Gerçek kullanıcılarla test edilmedi.
- Veriler dosyada sabittir, kendiliğinden güncellenmez.
- Eğitim amaçlıdır, yatırım tavsiyesi değildir.

## Geliştirme

Kaynak `src/index.src.html` içinde. Değişiklikten sonra:

```
npm install
npm run build
```

Derleme Tailwind CSS'i, Chart.js'i ve yazı tiplerini tek `index.html` dosyasına gömer. Python 3 gerekir.

Yapay zekâ araçlarının (Gemini, Claude) desteğiyle geliştirildi. Gömülü bileşenler: Chart.js ve Tailwind CSS (MIT), Fraunces ve DM Sans (SIL OFL).
