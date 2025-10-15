# -*- coding: utf-8 -*-

import time, sys
from colorama import init
init()

def yaz(text, color="\033[31m", cps=25):  # 31 = kırmızı
    delay = 1.0 / cps
    for ch in text:
        sys.stdout.write(f"{color}{ch}\033[0m")
        sys.stdout.flush()
        time.sleep(delay)
    print()

lyrics = [
    "Bu aşk fazla sana...",
    "Dayanmaz buna hiçbir kadın, hiçbir adam...",
    "Beni biraz anlasaydın, çoktan çözerdin sırrımı...",
    "Bu aşk fazla sana..."
]

for line in lyrics:
    yaz(line)
    time.sleep(1.2)

