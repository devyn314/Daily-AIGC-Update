import json
from jinja2 import Template
import os

class HTMLGenerator:
    def __init__(self, config_file='config.json'):
        with open(config_file, 'r', encoding='utf-8') as f:
            self.config = json.load(f)
    
    def load_template(self):
        """加载HTML模板"""
        with open('templates/index.html', 'r', encoding='utf-8') as f:
            return Template(f.read())
    
    def generate_html(self, items):
        """生成HTML页面"""
        template = self.load_template()
        
        html_content = template.render(
            items=items,
            generated_time=json.loads(json.dumps({'now': '刚刚'}))['now'],
            total_count=len(items)
        )
        
        # 确保输出目录存在
        os.makedirs(os.path.dirname(self.config['output_file']), exist_ok=True)
        
        with open(self.config['output_file'], 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        print(f"HTML页面已生成: {self.config['output_file']}")

if __name__ == "__main__":
    generator = HTMLGenerator()
    
    # 测试数据
    test_items = [
        {
            'title': 'OpenAI发布新一代多模态模型',
            'source': '机器之心',
            'link': 'https://example.com',
            'published': '2024-01-15',
            'summary': 'OpenAI最新发布了支持图像、语音、文本的多模态大模型...'
        }
    ]
    
    generator.generate_html(test_items)