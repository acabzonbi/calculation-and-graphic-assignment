from datetime import datetime
from typing import List, Optional
import os


class TextDocument:
    def __init__(self, title: str = "Без назви", content: str = ""):
        self.title = title
        self._content = content
        #self._history: List[str] = [content]
        self._history: List[str] = []
        self.created_at = datetime.now()
        self.modified_at = self.created_at
        self.filepath: Optional[str] = None

    @property
    def content(self) -> str:
        return self._content

    @content.setter
    def content(self, value: str) -> None:
        self._history.append(self._content)
        if len(self._history) > 12:
            self._history.pop(0)
        self._content = value
        self.modified_at = datetime.now()

    @property
    def length(self) -> int:
        return len(self._content)

    @property
    def is_empty(self) -> bool:
        return not self._content.strip()

    def undo(self) -> bool:
        if not self._history:
            return False
        self._content = self._history.pop()
        self.modified_at = datetime.now()
        return True
    
#    def undo(self) -> bool:
#        if len(self._history) <= 1:
#            return False
#        self._history.pop()
#        self._content = self._history[-1]
#        self.modified_at = datetime.now()
#        return True

    def replace_all(self, old: str, new: str) -> int:
        count = self._content.count(old) if old else 0
        if count:
            self.content = self._content.replace(old, new)
        return count

    def find_all(self, sub: str) -> List[int]:
        pos, start = [], 0
        while True:
            i = self._content.find(sub, start)
            if i == -1:
                break
            pos.append(i)
            start = i + 1
        return pos

    def load_from_file(self, path: str) -> None:
        if not os.path.exists(path):
            raise FileNotFoundError(f"Файл '{path}' не знайдено")
        with open(path, "r", encoding="utf-8") as f:
            self.content = f.read()
        self.filepath = path
        self.title = os.path.basename(path)

    def save_to_file(self, path: Optional[str] = None) -> str:
        path = path or self.filepath
        if not path:
            raise ValueError("Не вказано шлях")
        with open(path, "w", encoding="utf-8") as f:
            f.write(self._content)
        self.filepath = path
        return path

    def preview(self, n: int = 150) -> str:
        return self._content if len(self._content) <= n else self._content[:n] + "..."

    def get_info(self) -> str:
        return (f"Документ: '{self.title}'\n"
                f"Створено: {self.created_at.strftime('%Y-%m-%d %H:%M')}\n"
                f"Змінено:  {self.modified_at.strftime('%Y-%m-%d %H:%M')}\n"
                f"Довжина:  {self.length} симв.\n"
                f"Файл:     {self.filepath or 'не збережено'}")

    def __str__(self):
        return f"TextDocument('{self.title}', {self.length} chars)"


class DocumentManager:
    def __init__(self):
        self._docs: List[TextDocument] = []
        self._idx = -1

    @property
    def current(self) -> Optional[TextDocument]:
        return self._docs[self._idx] if 0 <= self._idx < len(self._docs) else None

    def create_new(self, title: str = "Новий документ") -> TextDocument:
        doc = TextDocument(title=title)
        self._docs.append(doc)
        self._idx = len(self._docs) - 1
        return doc

    def switch_to(self, i: int) -> bool:
        if 0 <= i < len(self._docs):
            self._idx = i
            return True
        return False

    def list_docs(self) -> str:
        if not self._docs:
            return "Немає документів."
        return "\n".join(
            f"{'→' if i == self._idx else ' '} [{i}] {d.title} ({d.length} симв.)"
            for i, d in enumerate(self._docs)
        )

    def remove_current(self) -> bool:
        if not self._docs:
            return False
        self._docs.pop(self._idx)
        self._idx = min(self._idx, len(self._docs) - 1)
        return True


