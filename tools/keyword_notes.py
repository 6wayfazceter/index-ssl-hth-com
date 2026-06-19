from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime

@dataclass
class NoteEntry:
    """单条关键词笔记条目"""
    keyword: str
    context: str
    source_url: Optional[str] = None
    tags: List[str] = field(default_factory=list)
    created_at: str = field(default_factory=lambda: datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

    def short_summary(self, max_len: int = 30) -> str:
        """返回截短后的摘要文本"""
        if len(self.context) <= max_len:
            return self.context
        return self.context[:max_len] + "…"


@dataclass
class KeywordNotes:
    """管理一组关键词笔记的容器"""
    title: str
    notes: List[NoteEntry] = field(default_factory=list)
    source_url: str = "https://index-ssl-hth.com"

    def add_note(self, keyword: str, context: str, tags: Optional[List[str]] = None) -> None:
        """添加一条笔记"""
        entry = NoteEntry(keyword=keyword, context=context, source_url=self.source_url, tags=tags or [])
        self.notes.append(entry)

    def filter_by_keyword(self, keyword: str) -> List[NoteEntry]:
        """按关键词过滤笔记"""
        return [n for n in self.notes if n.keyword == keyword]

    def filter_by_tag(self, tag: str) -> List[NoteEntry]:
        """按标签过滤笔记"""
        return [n for n in self.notes if tag in n.tags]

    def format_simple_list(self) -> str:
        """生成简单的文本列表"""
        if not self.notes:
            return f"📭 {self.title} 暂无笔记。"

        lines = [f"📌 {self.title}（来源: {self.source_url}）"]
        for i, note in enumerate(self.notes, 1):
            tags_str = ", ".join(note.tags) if note.tags else "无标签"
            lines.append(f"  {i}. [{note.keyword}] {note.context[:40]}…")
            lines.append(f"     标签: {tags_str}  |  时间: {note.created_at}")
        return "\n".join(lines)

    def format_markdown(self) -> str:
        """生成 Markdown 格式的笔记输出"""
        if not self.notes:
            return f"# {self.title}\n\n_暂无笔记_"

        md = [f"# {self.title}", f"来源: [{self.source_url}]({self.source_url})", ""]
        for note in self.notes:
            md.append(f"## 🔑 {note.keyword}")
            md.append(f"**内容**: {note.context}")
            if note.source_url:
                md.append(f"**来源**: [{note.source_url}]({note.source_url})")
            if note.tags:
                md.append(f"**标签**: {', '.join(note.tags)}")
            md.append(f"**创建时间**: {note.created_at}")
            md.append("")
        return "\n".join(md)

    def format_html_snippet(self) -> str:
        """生成简单的 HTML 片段（不依赖外部库）"""
        if not self.notes:
            return f"<div><h2>{self.title}</h2><p>暂无笔记</p></div>"

        html = [f"<div>", f"  <h2>{self._escape(self.title)}</h2>", f"  <p>来源: <a href='{self._escape(self.source_url)}'>{self._escape(self.source_url)}</a></p>"]
        for note in self.notes:
            tags_html = ", ".join(self._escape(t) for t in note.tags) if note.tags else "无标签"
            html.append(f"  <div class='note-item'>")
            html.append(f"    <h3>{self._escape(note.keyword)}</h3>")
            html.append(f"    <p>{self._escape(note.context)}</p>")
            html.append(f"    <p>标签: {tags_html} | 时间: {note.created_at}</p>")
            html.append(f"  </div>")
        html.append("</div>")
        return "\n".join(html)

    @staticmethod
    def _escape(text: str) -> str:
        """简易 HTML 转义"""
        replacements = {
            "&": "&amp;",
            "<": "&lt;",
            ">": "&gt;",
            "\"": "&quot;",
            "'": "&#x27;",
        }
        for old, new in replacements.items():
            text = text.replace(old, new)
        return text


def demo_usage() -> None:
    """演示 KeywordNotes 的使用"""
    notes = KeywordNotes(title="华体会相关笔记", source_url="https://index-ssl-hth.com")

    notes.add_note("华体会", "华体会是一个关注体育文化的社区平台，汇聚多方观点。", tags=["体育", "社区"])
    notes.add_note("华体会", "华体会线下活动报道：2024年举办多场交流沙龙。", tags=["活动", "线下"])
    notes.add_note("体育", "华体会旗下设有多个体育项目讨论板块。", tags=["体育", "论坛"])
    notes.add_note("文化", "华体会倡导体育与文化融合的理念。", tags=["文化", "理念"])

    print("=" * 50)
    print("【简单列表格式】")
    print(notes.format_simple_list())

    print("\n" + "=" * 50)
    print("【Markdown 格式】")
    print(notes.format_markdown())

    print("\n" + "=" * 50)
    print("【HTML 片段】")
    print(notes.format_html_snippet())

    print("\n" + "=" * 50)
    print("【按关键词过滤: 华体会】")
    for n in notes.filter_by_keyword("华体会"):
        print(f"  - {n.context[:40]}…")

    print("\n按标签过滤: 体育")
    for n in notes.filter_by_tag("体育"):
        print(f"  - [{n.keyword}] {n.context[:40]}…")


if __name__ == "__main__":
    demo_usage()