import json
import re
from datetime import datetime

class ContentProcessor:
    def __init__(self, config_file='config.json'):
        with open(config_file, 'r', encoding='utf-8') as f:
            self.config = json.load(f)
    
    def filter_by_keywords(self, items):
        """根据关键词过滤内容"""
        filtered_items = []
        keywords = [kw.lower() for kw in self.config['keywords']]
        
        for item in items:
            title = item['title'].lower()
            summary = item.get('summary', '').lower()
            
            # 检查标题或摘要中是否包含关键词
            for keyword in keywords:
                if keyword in title or keyword in summary:
                    filtered_items.append(item)
                    break
        
        return filtered_items
    
    def remove_duplicates(self, items):
        """去除重复内容（基于标题相似性）"""
        seen_titles = set()
        unique_items = []
        
        for item in items:
            # 简化的去重：标准化标题
            normalized_title = re.sub(r'[^\w]', '', item['title'].lower())
            if normalized_title not in seen_titles:
                seen_titles.add(normalized_title)
                unique_items.append(item)
        
        return unique_items
    
    def sort_by_relevance(self, items):
        """按相关性排序（简单实现：包含关键词数量）"""
        keywords = [kw.lower() for kw in self.config['keywords']]
        
        def relevance_score(item):
            title = item['title'].lower()
            score = sum(1 for keyword in keywords if keyword in title)
            return score
        
        return sorted(items, key=relevance_score, reverse=True)
    
    def process(self, items):
        """处理内容流水线"""
        filtered = self.filter_by_keywords(items)
        unique = self.remove_duplicates(filtered)
        sorted_items = self.sort_by_relevance(unique)
        
        # 限制数量
        return sorted_items[:self.config['max_items']]

if __name__ == "__main__":
    processor = ContentProcessor()
    
    # 测试数据
    test_items = [
        {'title': '最新GPT-4技术突破', 'source': '测试', 'link': '#', 'summary': 'GPT-4新进展'},
        {'title': 'AIGC在艺术创作中的应用', 'source': '测试', 'link': '#', 'summary': '艺术AIGC'}
    ]
    
    processed = processor.process(test_items)
    print(f"处理后剩余 {len(processed)} 条内容")