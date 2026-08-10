#!/usr/bin/env python3
"""
批次MD文件查询工具
"""

import json
import re
import os
from pathlib import Path
import argparse


class BatchSearcher:
    def __init__(self, batch_dir="data/batch_md"):
        self.batch_dir = Path(batch_dir)
        self.metadata_file = self.batch_dir / "metadata.json"
        self.batch_info_file = self.batch_dir / "batch_info.json"

        if not self.batch_dir.exists():
            print(f"错误: 批次目录不存在 {self.batch_dir}")
            exit(1)

        # 加载元数据
        self.metadata = self.load_json(self.metadata_file)
        self.batch_info = self.load_json(self.batch_info_file)

    def load_json(self, filepath):
        """加载JSON文件"""
        if filepath.exists():
            with open(filepath, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {}

    def search_paper(self, paper_id):
        """搜索论文"""
        paper_id = paper_id.upper()

        if paper_id in self.metadata.get('papers', {}):
            paper_info = self.metadata['papers'][paper_id]
            batch_mapping = self.batch_info.get('batch_mapping', {})

            if paper_id in batch_mapping:
                batch_info = batch_mapping[paper_id]
                batch_file = self.batch_dir / batch_info['filename']
                position = batch_info['batch_position']

                print(f"\n📄 找到论文: {paper_info['title']}")
                print(f"   作者: {', '.join(paper_info['authors'])}")
                print(f"   年份: {paper_info.get('year', '未知')}")
                print(f"   文件: {paper_info['file_name']}")
                print(f"   批次: {batch_info['filename']} (位置: #{position})")
                print(f"   原始路径: {paper_info['file_path']}")

                # 显示在批次文件中的位置
                self.show_in_batch(batch_file, position)

                return paper_info
            else:
                print(f"❌ 论文 {paper_id} 未找到批次信息")
        else:
            print(f"❌ 未找到论文 {paper_id}")

        return None

    def show_in_batch(self, batch_file, position):
        """显示在批次文件中的内容"""
        try:
            with open(batch_file, 'r', encoding='utf-8') as f:
                content = f.read()

            # 找到该论文的位置
            # 使用分隔符定位
            separators = list(re.finditer(r'^---\s*$', content, re.MULTILINE))

            if position <= len(separators):
                start_pos = separators[position - 1].start() if position > 1 else 0
                end_pos = separators[position].start() if position < len(separators) else len(content)

                paper_content = content[start_pos:end_pos]
                lines = paper_content.strip().split('\n')

                print(f"\n📝 在批次文件中的内容预览:")
                for line in lines[:15]:  # 显示前15行
                    if line.strip():
                        print(f"   {line[:80]}")
                if len(lines) > 15:
                    print(f"   ... (还有 {len(lines) - 15} 行)")

        except Exception as e:
            print(f"无法读取批次文件: {e}")

    def open_pdf(self, paper_id):
        """打开PDF文件"""
        if paper_id in self.metadata.get('papers', {}):
            paper_info = self.metadata['papers'][paper_id]
            pdf_path = paper_info['file_path']

            if os.path.exists(pdf_path):
                print(f"正在打开: {pdf_path}")

                # 根据不同系统打开文件
                import sys
                if sys.platform == 'darwin':  # macOS
                    os.system(f'open "{pdf_path}"')
                elif sys.platform == 'win32':  # Windows
                    os.startfile(pdf_path)
                else:  # Linux
                    os.system(f'xdg-open "{pdf_path}"')

                return True
            else:
                print(f"文件不存在: {pdf_path}")
                return False
        else:
            print(f"未找到论文: {paper_id}")
            return False

    def list_batches(self):
        """列出所有批次"""
        batches = self.batch_info.get('batches', [])

        print(f"\n🗂️ 批次文件列表 ({len(batches)} 个批次):")
        print("=" * 60)

        for batch in batches:
            print(f"\n批次 #{batch['batch_id']}: {batch['filename']}")
            print(f"   论文数: {batch['paper_count']}")
            print(f"   文件大小: {batch['file_size'] / 1024:.1f} KB")
            print(f"   示例论文: {', '.join(batch['papers'][:3])}")

    def search_in_batches(self, keyword):
        """在所有批次中搜索关键词"""
        print(f"\n🔍 搜索关键词: '{keyword}'")
        print("=" * 60)

        results = []

        # 搜索元数据
        for paper_id, paper_info in self.metadata.get('papers', {}).items():
            if (keyword.lower() in paper_info['title'].lower() or
                    any(keyword.lower() in author.lower() for author in paper_info['authors'])):
                results.append((paper_id, paper_info))

        print(f"找到 {len(results)} 篇相关论文:")
        for i, (paper_id, paper_info) in enumerate(results[:20], 1):
            print(f"{i:2d}. {paper_info['title'][:60]}...")
            print(f"    作者: {', '.join(paper_info['authors'][:2])}")
            print(f"    ID: {paper_id}")

        return results


def main():
    parser = argparse.ArgumentParser(description='批次MD文件查询工具')
    parser.add_argument('-d', '--dir', default='data/batch_md',
                        help='批次文件目录 (默认: data/batch_md)')
    parser.add_argument('command', nargs='?', default='help',
                        help='命令: search, open, list, find')

    parser.add_argument('args', nargs='*', help='命令参数')

    args = parser.parse_args()

    searcher = BatchSearcher(args.dir)

    if args.command == 'search':
        if args.args:
            searcher.search_paper(args.args[0])
        else:
            print("请提供论文ID")

    elif args.command == 'open':
        if args.args:
            searcher.open_pdf(args.args[0])
        else:
            print("请提供论文ID")

    elif args.command == 'list':
        searcher.list_batches()

    elif args.command == 'find':
        if args.args:
            keyword = ' '.join(args.args)
            searcher.search_in_batches(keyword)
        else:
            print("请提供搜索关键词")

    else:
        print("""
使用方法:
  python batch_search.py search <论文ID>     # 搜索论文
  python batch_search.py open <论文ID>       # 打开PDF
  python batch_search.py list               # 列出所有批次
  python batch_search.py find <关键词>       # 搜索关键词

示例:
  python batch_search.py search PAPER_ABC123
  python batch_search.py find "deep learning"
  python batch_search.py list
        """)


if __name__ == "__main__":
    main()