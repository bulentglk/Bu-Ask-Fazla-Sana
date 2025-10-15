# 🎤 Terminal Karaoke (Şebnem Ferah - Bu Aşk Fazla Sana)

Bu proje, `.mp3` ve `.lrc` dosyalarını senkronize eden **terminal tabanlı karaoke** uygulamasıdır.  
Yazılar renkli, zamanlı ve “akıllı hız” algoritmasıyla ekranda akar.  

## 🚀 Özellikler
- MP3 ve LRC dosyasıyla senkronize çalışır  
- Renkli yazı akışı (mavi → mor → sarı)  
- Nakaratta otomatik yavaşlama  
- Hız: `--cps` parametresiyle ayarlanabilir  
- `pygame` tabanlı ses oynatıcı  
- ANSI/Colorama renk desteği  

## 🧠 Kullanım
```bash
python karaoke.py "SebnemFerah-BuAskFazlaSana.mp3.mp3" "SebnemFerah-BuAskFazlaSana.lrc" --cps 36 --chorus "bu aşk fazla sana"

🧩 Gereksinimler
pip install -r requirements.txt

Yapan
**Bülent G.** 
