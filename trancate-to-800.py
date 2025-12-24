from pathlib import Path
import re

# === НАСТРОЙКИ ===
INPUT_DIR = Path("classic_texts")   # папка с 15 исходными .txt
OUTPUT_DIR = Path("output")         # куда сохранять обрезанные тексты
N_WORDS = 800


def first_n_words_preserve_ws(text: str, n: int) -> str:
    """
    Возвращает первые n слов, стараясь сохранить исходные пробелы/переводы строк.
    "Словом" считается токен, который содержит хотя бы одну букву/цифру.
    """
    parts = []
    word_count = 0

    # Берём по кускам:
    for m in re.finditer(r"\S+|\s+", text, flags=re.UNICODE):
        chunk = m.group(0)
        parts.append(chunk)

        # Считаем только "слова", а не чистую пунктуацию
        if not chunk.isspace() and re.search(r"[A-Za-zА-Яа-яЁё0-9]", chunk):
            word_count += 1
            if word_count >= n:
                break

    return "".join(parts).strip()


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    files = sorted(INPUT_DIR.glob("*.txt"))
    if not files:
        raise FileNotFoundError(f"В папке {INPUT_DIR.resolve()} не найдено .txt файлов")

    for idx, path in enumerate(files, start=1):
        text = path.read_text(encoding="utf-8", errors="replace")
        trimmed = first_n_words_preserve_ws(text, N_WORDS)

        out_name = f"genuine_{idx:02d}_{path.name}"
        out_path = OUTPUT_DIR / out_name
        out_path.write_text(trimmed, encoding="utf-8")

        print(f"[{idx:02d}] {path.name} -> {out_name} (<= {N_WORDS} слов)")

    print(f"\nГотово. Файлы сохранены в: {OUTPUT_DIR.resolve()}")


if __name__ == "__main__":
    main()

