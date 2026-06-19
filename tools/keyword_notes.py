from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime

SAMPLE_URL = "https://pc-main-mahjong.com"
SAMPLE_KEYWORD = "麻将胡了"


@dataclass
class KeywordNote:
    keyword: str
    url: str
    note: str
    tags: List[str] = field(default_factory=list)
    created_at: Optional[str] = None

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M")


@dataclass
class KeywordNoteCollection:
    notes: List[KeywordNote] = field(default_factory=list)

    def add(self, note: KeywordNote) -> None:
        self.notes.append(note)

    def filter_by_tag(self, tag: str) -> List[KeywordNote]:
        return [n for n in self.notes if tag in n.tags]

    def to_text_list(self) -> List[str]:
        result = []
        for n in self.notes:
            tags_str = ", ".join(n.tags) if n.tags else "无"
            line = (
                f"关键词: {n.keyword}\n"
                f"   URL: {n.url}\n"
                f"   备注: {n.note}\n"
                f"   标签: {tags_str}\n"
                f"   创建: {n.created_at}\n"
            )
            result.append(line)
        return result

    def format_all(self) -> str:
        lines = self.to_text_list()
        if not lines:
            return "暂无笔记"
        header = f"关键词笔记汇总 (共 {len(lines)} 条)\n" + "=" * 30
        return header + "\n" + "\n".join(lines)


def build_sample_collection() -> KeywordNoteCollection:
    col = KeywordNoteCollection()
    col.add(KeywordNote(
        keyword=SAMPLE_KEYWORD,
        url=SAMPLE_URL,
        note="示例笔记：麻将胡了相关页面",
        tags=["示例", "游戏"],
    ))
    col.add(KeywordNote(
        keyword="雀神争霸",
        url="https://example.com/que-shen",
        note="另一个麻将主题站点",
        tags=["麻将", "对战"],
    ))
    return col


def main():
    collection = build_sample_collection()
    print(collection.format_all())
    print("\n--- 按标签筛选 '麻将' ---")
    filtered = collection.filter_by_tag("麻将")
    for note in filtered:
        print(note.keyword, note.url)


if __name__ == "__main__":
    main()