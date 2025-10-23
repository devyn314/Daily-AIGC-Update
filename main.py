#!/usr/bin/env python3
from scripts.crawler import AIGCCrawler
from scripts.processor import ContentProcessor
from scripts.generator import HTMLGenerator
from datetime import datetime
import json

def main():
    print("开始执行AIGC内容聚合...")
    
    # 1. 抓取内容
    print("步骤1: 抓取内容")
    crawler = AIGCCrawler()
    raw_items = crawler.crawl_all()
    print(f"原始内容: {len(raw_items)} 条")
    
    # 2. 处理内容
    print("步骤2: 处理内容")
    processor = ContentProcessor()
    processed_items = processor.process(raw_items)
    print(f"处理后内容: {len(processed_items)} 条")
    
    # 3. 生成HTML
    print("步骤3: 生成HTML页面")
    generator = HTMLGenerator()
    generator.generate_html(processed_items)
    
    print("AIGC内容聚合完成!")

if __name__ == "__main__":
    main()