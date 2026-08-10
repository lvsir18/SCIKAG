#!/usr/bin/env python3
"""
PDF批量转MD - 优化稳定版
带进度保存，避免内存溢出
"""

import sys
import os
import gc
from pathlib import Path
import time

try:
    import fitz

    print("✅ PyMuPDF 已安装")
except ImportError:
    print("❌ 请安装: pip install PyMuPDF")
    sys.exit(1)


class PDFBatchConverter:
    def __init__(self, pdf_folder, output_dir, batch_size=200):
        self.pdf_folder = Path(pdf_folder)
        self.output_dir = Path(output_dir)
        self.batch_size = batch_size
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def extract_with_progress(self, pdf_path, max_pages=None):
        """带进度提示的提取"""
        try:
            with fitz.open(pdf_path) as doc:
                total_pages = len(doc)
                if max_pages:
                    total_pages = min(total_pages, max_pages)

                pages_content = []
                for page_num in range(total_pages):
                    page = doc.load_page(page_num)
                    text = page.get_text()

                    if text.strip():
                        # 保留换行符，但清理多余空格
                        lines = [line.strip() for line in text.split('\n') if line.strip()]
                        cleaned_text = '\n'.join(lines)
                        pages_content.append(f"### 第 {page_num + 1}/{len(doc)} 页\n{cleaned_text}\n")

                if pages_content:
                    return "\n".join(pages_content)
                else:
                    return "# 扫描件或图像PDF\n此PDF可能只包含图像，无文本内容。"

        except Exception as e:
            return f"# 提取错误\n错误信息: {str(e)}"

    def process_single_batch(self, batch_num, pdf_files):
        """处理单个批次"""
        batch_file = self.output_dir / f"batch_{batch_num:03d}.md"

        print(f"\n📦 批次 {batch_num}: 处理 {len(pdf_files)} 个PDF")

        with open(batch_file, 'w', encoding='utf-8') as f:
            # 写入头部
            f.write(f"# 批次 {batch_num}\n\n")
            f.write(f"生成时间: {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"包含文件: {len(pdf_files)} 个\n\n")
            f.write("=" * 50 + "\n\n")

            # 处理每个PDF
            for idx, pdf_file in enumerate(pdf_files, 1):
                print(f"  [{idx}/{len(pdf_files)}] {pdf_file.name}")

                # 提取内容
                content = self.extract_with_progress(pdf_file)

                # 写入到文件
                f.write(f"## 📄 {idx}. {pdf_file.name}\n\n")
                f.write(f"**路径:** `{pdf_file}`\n")
                f.write(f"**大小:** {pdf_file.stat().st_size / 1024:.1f} KB\n\n")
                f.write(content)
                f.write("\n" + "-" * 40 + "\n\n")

                # 定期刷新缓冲区并清理内存
                if idx % 20 == 0:
                    f.flush()
                    gc.collect()

        # 获取文件大小
        size_mb = batch_file.stat().st_size / 1024 / 1024

        print(f"✅ 批次 {batch_num} 完成: {size_mb:.2f} MB")
        return batch_file, size_mb

    def run(self, limit=None):
        """运行转换"""
        # 获取PDF文件
        pdf_files = []
        for ext in ['.pdf']:
            files = list(self.pdf_folder.glob(f"*{ext}"))
            pdf_files.extend(files)

        if not pdf_files:
            print("❌ 未找到PDF文件")
            return

        # 排序
        pdf_files.sort(key=lambda x: x.name.lower())

        if limit:
            pdf_files = pdf_files[:limit]

        print(f"📊 找到 {len(pdf_files)} 个PDF文件")
        print(f"📦 将分为 {(len(pdf_files) + self.batch_size - 1) // self.batch_size} 个批次")

        # 分批处理
        results = []
        for batch_start in range(0, len(pdf_files), self.batch_size):
            batch_num = batch_start // self.batch_size + 1
            batch_files = pdf_files[batch_start:batch_start + self.batch_size]

            batch_file, size_mb = self.process_single_batch(batch_num, batch_files)
            results.append((batch_num, batch_file, size_mb))

            # 进度
            progress = min(batch_start + self.batch_size, len(pdf_files)) / len(pdf_files) * 100
            print(f"📈 总进度: {progress:.1f}%")

        # 创建简单索引
        self.create_index(results, len(pdf_files))

        return results

    def create_index(self, results, total_pdfs):
        """创建索引"""
        index_file = self.output_dir / "INDEX.md"

        with open(index_file, 'w', encoding='utf-8') as f:
            f.write(f"# PDF批次索引\n\n")
            f.write(f"总PDF数: {total_pdfs}\n")
            f.write(f"批次数量: {len(results)}\n")
            f.write(f"生成时间: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")

            for batch_num, batch_file, size_mb in results:
                f.write(f"## 批次 {batch_num}\n")
                f.write(f"- 文件: [{batch_file.name}](./{batch_file.name})\n")
                f.write(f"- 大小: {size_mb:.2f} MB\n")
                f.write(
                    f"- 包含: {self.batch_size if batch_num < len(results) else total_pdfs % self.batch_size or self.batch_size} 个PDF\n\n")

        print(f"\n✅ 索引文件: {index_file}")


# 使用示例
if __name__ == "__main__":
    # 配置
    PDF_FOLDER = "./raw_pdfs"  # 你的PDF文件夹
    OUTPUT_DIR = "./full_batches"  # 输出目录
    BATCH_SIZE = 200  # 每批200个

    # 创建转换器
    converter = PDFBatchConverter(PDF_FOLDER, OUTPUT_DIR, BATCH_SIZE)

    # 运行（可加limit参数测试，如limit=10）
    print("=" * 60)
    print("PDF批量转换 - 完整内容版")
    print("=" * 60)

    converter.run()  # 完整运行
    # converter.run(limit=10)  # 测试运行，只处理10个