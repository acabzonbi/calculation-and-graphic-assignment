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
