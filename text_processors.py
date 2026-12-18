from collections import Counter
from typing import List, Tuple
import string
import re
from text_document import TextDocument


class TextAnalyzer:  # статистика
    def __init__(self, doc: TextDocument):
        self.doc = doc

    def _words(self) -> List[str]:
        t = str.maketrans("", "", string.punctuation + "«»„“”")
        return [w for w in self.doc.content.translate(t).split() if w]

    def char_count(self, spaces=True) -> int:
        return len(self.doc.content) if spaces else len(re.sub(r'\s', '', self.doc.content))

    def word_count(self) -> int:
        return len(self._words())

    def sentence_count(self) -> int:
        parts = re.split(r'[.!?]+', self.doc.content.strip())
        return len([s for s in parts if s.strip()]) if self.doc.content.strip() else 0

    def unique_words(self) -> int:
        return len({w.lower() for w in self._words()})

    def avg_len(self) -> float:
        w = self._words()
        return round(sum(map(len, w)) / len(w), 2) if w else 0.0

    def top_words(self, n=5) -> List[Tuple[str, int]]:
        return Counter(w.lower() for w in self._words()).most_common(n)

    def is_palindrome(self) -> bool:
        c = re.sub(r'[^a-zA-Zа-яА-ЯіїєґІЇЄҐ0-9]', '', self.doc.content.lower())
        return bool(c) and c == c[::-1]

    def full_stats(self) -> str:
        lines = [
            "     СТАТИСТИКА     ",
            f"Символів (з/без пробілів): {self.char_count(True)} / {self.char_count(False)}",
            f"Слів / унікальних: {self.word_count()} / {self.unique_words()}",
            f"Речень: {self.sentence_count()} | Сер. довжина слова: {self.avg_len()}",
            f"Паліндром: {'Так ✓' if self.is_palindrome() else 'Ні'}",
        ]
        top = self.top_words()
        if top:
            lines.append("Топ слів:")
            for w, c in top:
                lines.append(f"  {w:12} {c:3} {'█' * min(c, 12)}")
        return "\n".join(lines)


class TextFormatter: # форматування
    def __init__(self, doc: TextDocument):
        self.doc = doc

    def upper(self): self.doc.content = self.doc.content.upper()
    def lower(self): self.doc.content = self.doc.content.lower()
    def title(self): self.doc.content = self.doc.content.title()
    def reverse(self): self.doc.content = self.doc.content[::-1]
    def reverse_words(self): self.doc.content = " ".join(reversed(self.doc.content.split()))
    def strip_spaces(self):
        t = re.sub(r'[ \t]+', ' ', self.doc.content)
        self.doc.content = re.sub(r'\n{3,}', '\n\n', t).strip()
    def no_punct(self):
        t = str.maketrans("", "", string.punctuation + "«»„“”")
        self.doc.content = self.doc.content.translate(t)
    def swap(self): self.doc.content = self.doc.content.swapcase()


class CaesarCipher:
    LAT, UKR = "abcdefghijklmnopqrstuvwxyz", "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"

    def __init__(self, doc: TextDocument, shift: int = 3):
        self.doc, self.shift = doc, shift

    def _shift(self, ch: str, s: int) -> str:
        low = ch.lower()
        for alph in (self.LAT, self.UKR):
            if low in alph:
                new = alph[(alph.index(low) + s) % len(alph)]
                return new.upper() if ch.isupper() else new
        return ch

    def encrypt(self):
        self.doc.content = "".join(self._shift(c, self.shift) for c in self.doc.content)

    def decrypt(self):
        self.doc.content = "".join(self._shift(c, -self.shift) for c in self.doc.content)


class TextReportGenerator:
    def __init__(self, doc: TextDocument):
        self.doc = doc
        self.an = TextAnalyzer(doc)

    def generate(self) -> str:
        return "\n".join([
            "=====================================",
            "    ЗВІТ ПО ТЕКСТОВОМУ ДОКУМЕНТУ     ",
            "=====================================",
            "", self.doc.get_info(), "", self.an.full_stats(),
            "", "---- Перегляд ----", self.doc.preview(100),
            f"\nЗвіт: {self.doc.modified_at.strftime('%Y-%m-%d %H:%M')}"
        ])

    def save(self, path="report.txt") -> str:
        with open(path, "w", encoding="utf-8") as f:
            f.write(self.generate())
        return path


