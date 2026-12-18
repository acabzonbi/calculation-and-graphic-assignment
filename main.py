import sys
from text_document import DocumentManager
from text_processors import TextAnalyzer, TextFormatter, CaesarCipher, TextReportGenerator


def header(m):
    print("=" * 50)
    print("  ПРОГРАМА ОБРОБКИ ТЕКСТІВ")
    print("=" * 50)
    if m.current:
        print(f"Активний: [{m.current.title}] ({m.current.length} симв.)")


def menu():
    print("""
1.Новий док  2.Ввести текст  3.Показати  4.Статистика
5.Формат     6.Пошук/заміна  7.Шифр      8.Undo
9.Файли     10.Звіт         11.Документи 12.Паліндром
                      0.Вийти
""")


def need(m):
    if m.current: return True
    print("Немає документа.")
    if input("Створити? (y/n) or (т/н): ").lower() in ("y", "т", "yes", "так"):
        m.create_new(input("Назва: ").strip() or "Новий")
        return True
    return False


def input_text(m):
    if not need(m): return
    print("Текст (END або 2 порожні = кінець):")
    lines, empty = [], 0
    while True:
        line = input()
        if line.strip().upper() == "END": break
        if not line:
            empty += 1
            if empty >= 2: break
            lines.append("")
        else:
            empty = 0
            lines.append(line)
    m.current.content = "\n".join(lines).rstrip("\n")
    print(f"✓ {m.current.length} симв.")


def do_format(m):
    if not need(m): return
    print("1.UPPER 2.lower 3.Title 4.Reverse 5.RevWords 6.Strip 7.NoPunct 8.Swap")
    c = input("→ ").strip()
    f = TextFormatter(m.current)
    acts = {"1": f.upper, "2": f.lower, "3": f.title, "4": f.reverse,
            "5": f.reverse_words, "6": f.strip_spaces, "7": f.no_punct, "8": f.swap}
    if c in acts: acts[c](); print("✓")
    else: print("?")


def do_search(m):
    if not need(m): return
    c = input("1.Знайти 2.Замінити - ").strip()
    if c == "1":
        p = m.current.find_all(input("Шукати: "))
        print(f"{len(p)}: {p}" if p else "Немає")
    elif c == "2":
        print(f"Замін: {m.current.replace_all(input('Що: '), input('На: '))}")


def do_cipher(m):
    if not need(m): return
    try: sh = int(input("Зсув (3): ") or 3)
    except: sh = 3
    cip = CaesarCipher(m.current, sh)
    c = input("1.Шифр 2.Дешифр - ").strip()
    if c == "1": cip.encrypt(); print("✓")
    elif c == "2": cip.decrypt(); print("✓")


def do_files(m):
    if not need(m): return
    c = input("1.Завантажити 2.Зберегти - ").strip()
    try:
        if c == "1":
            p = input("Назва: ").strip()
            m.current.load_from_file(p); print(f"✓ {p}")
        elif c == "2":
            p = input("Назва (Enter=поточна): ").strip() or None
            print(f"✓ {m.current.save_to_file(p)}")
    except Exception as e:
        print(f"Помилка: {e}")


def do_docs(m):
    print(m.list_docs())
    c = input("1.Перемкнути 2.Видалити - ").strip()
    if c == "1":
        try: print("✓" if m.switch_to(int(input("№: "))) else "Невірно")
        except: print("Число!")
    elif c == "2":
        print("✓" if m.remove_current() else "Порожньо")


def main():
    m = DocumentManager()
    m.create_new("Мій перший документ")
    while True:
        header(m); menu()
        ch = input("Вибір: ").strip()
        if ch == "0": print("До побачення!"); break
        elif ch == "1":
            m.create_new(input("Назва: ").strip() or "Новий"); print(f"✓ {m.current.title}")
        elif ch == "2": input_text(m)
        elif ch == "3":
            if need(m): print(f"\n-- {m.current.title} --\n{m.current.content or '(порожньо)'}")
        elif ch == "4":
            if need(m): print("\n" + TextAnalyzer(m.current).full_stats())
        elif ch == "5": do_format(m)
        elif ch == "6": do_search(m)
        elif ch == "7": do_cipher(m)
        elif ch == "8":
            if need(m): print("✓" if m.current.undo() else "Немає змін")
        elif ch == "9": do_files(m)
        elif ch == "10":
            if need(m):
                g = TextReportGenerator(m.current)
                print("\n" + g.generate())
                if input("Зберегти звіт? (y/n) or (т/н): ").lower() in ("y", "т", "yes", "так"):
                    print(f"✓ {g.save(input('Файл: ').strip() or 'report.txt')}")
        elif ch == "11": do_docs(m)
        elif ch == "12":
            if need(m):
                print("✓ Паліндром!" if TextAnalyzer(m.current).is_palindrome() else "✗ Ні")
        else: print("?")
        input("\nEnter...")


if __name__ == "__main__":
    try: main()
    except KeyboardInterrupt: print("\nВихід."); sys.exit(0)


