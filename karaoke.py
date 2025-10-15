# -*- coding: utf-8 -*-

import sys, time, re, os
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = "hide"   # pygame mesajını gizler
from typing import List, Tuple, Optional

import pygame


# -------------------- RENK KATMANI --------------------
# Windows'ta renkleri sağlam göstermek için colorama; yoksa ANSI'ye düş.
try:
    from colorama import init as colorama_init, Fore, Style
    colorama_init(autoreset=False, convert=True)  # convert=True -> Win konsolda ANSI çevir
    RESET   = Style.RESET_ALL
    RED     = Fore.RED
    YELLOW  = Fore.YELLOW
    CYAN    = Fore.CYAN
    MAGENTA = Fore.MAGENTA
    GREEN   = Fore.GREEN
    WHITE   = Fore.WHITE
except Exception:
    RESET   = "\033[0m"
    RED     = "\033[31m"
    YELLOW  = "\033[33m"
    CYAN    = "\033[36m"
    MAGENTA = "\033[35m"
    GREEN   = "\033[32m"
    WHITE   = "\033[37m"

def colorize(s: str, c: str) -> str:
    return f"{c}{s}{RESET}"
# ------------------------------------------------------

def typewriter(line: str, cps: int = 16, color: str = RED):
    """Harf harf yazdır (akıllı hız için cps dışarıdan gelir)."""
    delay = 1.0 / max(1, cps)
    for ch in line:
        sys.stdout.write(colorize(ch, color))
        sys.stdout.flush()
        time.sleep(delay)
    sys.stdout.write("\n")
    sys.stdout.flush()

def parse_lrc(path: str) -> List[Tuple[float, str]]:
    """
    [mm:ss.xx] / [mm:ss.xxx] satırlarını (saniye, söz) listesine çevirir.
    .xx = yüzde saniye, .xxx = milisaniye
    """
    out: List[Tuple[float, str]] = []
    ts = re.compile(r"\[(\d{1,2}):(\d{2})(?:\.(\d{1,3}))?\]")
    with open(path, "r", encoding="utf-8-sig") as f:  # BOM güvenli
        for raw in f:
            raw = raw.replace("\ufeff", "")  # görünmez BOM temizliği
            stamps = ts.findall(raw)
            if not stamps:
                # zaman etiketi yoksa, bir öncekinin hemen ardına koy (skip olmasın)
                text = raw.strip()
                if text:
                    out.append((out[-1][0] + 0.01 if out else 0.0, text))
                continue
            lyric = ts.sub("", raw).strip()
            for mm, ss, ms in stamps:
                total = int(mm) * 60 + int(ss)
                if ms:
                    total += int(ms) / (1000 if len(ms) == 3 else 100)
                out.append((total, lyric))
    out.sort(key=lambda x: x[0])
    return out

def run_sync(mp3_path: str, lrc_path: str, cps: int = 180, chorus_regex: Optional[str] = None):
    """MP3 ile LRC senkron çalıştırır (renkli + akıllı hız)."""
    raw_entries = parse_lrc(lrc_path)
    entries = [(ts, txt) for ts, txt in raw_entries if txt.strip()]
    if not entries:
        print("LRC boş ya da okunamadı.")
        return

    cre = re.compile(chorus_regex, re.IGNORECASE) if chorus_regex else None

    import pygame
    pygame.mixer.init()
    pygame.mixer.music.load(mp3_path)

    t0 = time.perf_counter()
    pygame.mixer.music.play(0, 0.0)

    # Mavi → Magenta → Sarı sırayla
    cycle_colors = (CYAN, MAGENTA, YELLOW)

    for idx, (ts_val, text) in enumerate(entries):
        # Hedef zamana kadar bekle
        while True:
            now = time.perf_counter() - t0
            wait = ts_val - now
            if wait <= 0:
                break
            time.sleep(min(wait, 0.01))

        # Renk seçimi (nakarat sarı)
        col = cycle_colors[idx % 3]
        if cre and cre.search(text):
            col = YELLOW

        # --- Akıllı hız ---
        base_cps = float(cps)      # üst sınır
        min_cps  = 7            # taban hız (çok yavaşlamasın)
        safe_pct = 1           # %10 tampon
        next_ts  = entries[idx+1][0] if idx + 1 < len(entries) else ts_val + 10.0
        available = max(0.15, next_ts - ts_val)  # bu satırı göstermek için kalan süre
        need_cps  = max(1.0, len(text) / max(0.1, available * safe_pct))
        adj_cps   = max(min_cps, min(base_cps, need_cps))

        # Nakaratı biraz yavaşlat (ama min_cps altına düşürme)
        if cre and cre.search(text):
            adj_cps = max(min_cps, adj_cps * 0.6)

        typewriter(text, cps=int(adj_cps), color=col)

    while pygame.mixer.music.get_busy():
        time.sleep(0.1)

if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) < 2:
        print('Kullanım: python karaoke.py <mp3_yolu> <lrc_yolu> [--cps 36] [--chorus "regex"]')
        sys.exit(0)
    mp3 = args[0]; lrc = args[1]
    cps = 36; chorus = None
    i = 2
    while i < len(args):
        if args[i] == "--cps" and i+1 < len(args):
            cps = int(args[i+1]); i += 2
        elif args[i] == "--chorus" and i+1 < len(args):
            chorus = args[i+1]; i += 2
        else:
            i += 1
    run_sync(mp3, lrc, cps=cps, chorus_regex=chorus)

    # powershell için cps 10       .\env\Scripts\python.exe .\karaoke.py "C:\Users\morcivennT\Downloads\SebnemFerah-BuAskFazlaSana.mp3.mp3" ".\SebnemFerah-BuAskFazlaSana.lrc" --cps 36 --chorus "bu aşk fazla sana"

