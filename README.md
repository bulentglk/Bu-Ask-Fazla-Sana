# 🎤 Bu Aşk Fazla Sana - Terminal Karaoke

Şebnem Ferah’ın efsane parçası *“Bu Aşk Fazla Sana”* için hazırlanmış renkli terminal karaoke uygulaması.  
Python ile yazıldı, şarkı sözleri `.lrc` dosyasından okunuyor ve terminalde renkli, zamanlı olarak akıyor.  

---

## 🚀 Özellikler
- 🎶 MP3 + LRC senkronizasyonu (pygame ile)
- 🌈 Renkli terminal çıktısı (colorama + ANSI)
- ⚡ Akıllı hız ayarı (satır uzunluğuna göre otomatik yavaşlama)
- 🔁 Mavi → Magenta → Sarı renk geçişleri
- 🕒 Milisaniye hassas zamanlama
- 🎤 Nakarat bölümleri özel renkte vurgulanır

---

## 💻 Kurulum
Projeyi klonla:
```bash
git clone https://github.com/bulentglk/Bu-Ask-Fazla-Sana-Karaoke.git
cd "Bu Ask Fazla Sana"

Gerekli kütüphaneleri yükle:
pip install -r requirements.txt

Kullanım
Terminalden çalıştır:
python karaoke.py "SebnemFerah-BuAskFazlaSana.mp3" "SebnemFerah-BuAskFazlaSana.lrc" --cps 10 --chorus "bu aşk fazla sana"
CTRL + F5 → renkli terminalde karaoke başlar. 🎧

Gereksinimler
Python 3.9+
pygame
colorama

Geliştiren
Bülent Gilik
