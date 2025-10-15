# -*- coding: utf-8 -*-
import sys, time, os
from typing import List
import pygame

def fmt(ts: float) -> str:
    m = int(ts // 60)
    s = int(ts % 60)
    cs = int(round((ts - int(ts)) * 100))  # centiseconds
    return f"[{m:02d}:{s:02d}.{cs:02d}]"

def read_lines(path: str):
    with open(path, "r", encoding="utf-8-sig") as f:
        lines = [ln.strip() for ln in f.readlines()]
    return [ln for ln in lines if ln != ""]


def record_lrc(mp3_path: str, lines_path: str, out_path: str):
    lines = read_lines(lines_path)
    if not lines:
        print("lyrics.txt boş gibi görünüyor.")
        return

    print("Komutlar: Enter = zaman damgala | p = pause/resume | b = geri al | q = çıkış\n")

    # pygame ile müziği yükle/çal
    pygame.mixer.init()
    pygame.mixer.music.load(mp3_path)

    timestamps: List[float] = []
    idx = 0
    paused = False

    print(f"Toplam {len(lines)} satır. Başlamak için Enter'a bas; şarkı çalacak.")
    input()

    t0 = time.perf_counter()
    pygame.mixer.music.play(loops=0, start=0.0)

    while idx < len(lines):
        print(f"\n> {idx+1}/{len(lines)}: {lines[idx]}")
        key = input().strip().lower()

        # q: çıkış
        if key == "q":
            pygame.mixer.music.stop()
            print("İptal edildi.")
            return

        # p: duraklat/devam
        if key == "p":
            if not paused:
                pygame.mixer.music.pause()
                paused = True
                print("(Duraklatıldı) Devam için tekrar 'p'")
            else:
                pygame.mixer.music.unpause()
                paused = False
                print("(Devam)")
            continue

        # b: bir önceki satıra geri dön
        if key == "b":
            if timestamps:
                timestamps.pop()
            idx = max(0, idx - 1)
            print("↩️ Geri alındı. Satırı tekrar zamanlayın.")
            continue

        # Enter (ya da boş) => zaman damgala
        now = time.perf_counter() - t0
        timestamps.append(now)
        print(f"⏱  {fmt(now)}")
        idx += 1

    # çıktı dosyasını yaz
    with open(out_path, "w", encoding="utf-8") as out:
        for ts, line in zip(timestamps, lines):
            out.write(f"{fmt(ts)} {line}\n")

    # şarkı bitene kadar beklemek istersen:
    # while pygame.mixer.music.get_busy():
    #     time.sleep(0.1)

    pygame.mixer.music.stop()
    print(f"\n✅ Kaydedildi: {out_path}")

if __name__ == "__main__":
    if len(sys.argv) < 4:
        print('Kullanım: python lrc_recorder.py "<mp3_yolu>" lyrics.txt output.lrc')
        sys.exit(0)
    record_lrc(sys.argv[1], sys.argv[2], sys.argv[3])

