import requests
import feedparser
import json
from bs4 import BeautifulSoup
from datetime import datetime, timedelta
import time

class AIGCCrawler:
    def __init__(self, config_file='config.json'):
        with open(config_file, 'r', encoding='utf-8') as f:
            self.config = json.load(f)
        
    def fetch_rss(self, source):
        """抓取RSS源"""
        try:
            feed = feedparser.parse(source['rss_url'])
            items = []
            for entry in feed.entries[:5]:
                items.append({
                    'title': entry.title,
                    'link': entry.link,
                    'source': source['name'],
                    'published': entry.get('published', ''),
                    'summary': entry.get('summary', '')[:200]
                })
            return items
        except Exception as e:
            print(f"Error fetching RSS {source['name']}: {e}")
            return []
    
    def fetch_hacker_news(self, source):
        """抓取Hacker News AI相关内容"""
        try:
            response = requests.get(source['api_url'])
            data = response.json()
            items = []
            for hit in data['hits'][:5]:
                items.append({
                    'title': hit['title'],
                    'link': hit['url'] if hit['url'] else f"https://news.ycombinator.com/item?id={hit['objectID']}",
                    'source': source['name'],
                    'published': datetime.fromtimestamp(hit['created_at_i']).isoformat(),
                    'summary': ''
                })
            return items
        except Exception as e:
            print(f"Error fetching Hacker News: {e}")
            return []
    
    def fetch_web_content(self, source):
        """抓取网页内容"""
        try:
            response = requests.get(source['url'])
            soup = BeautifulSoup(response.content, 'html.parser')
            
            items = []
            containers = soup.select(source['selectors']['container'])[:5]
            
            for container in containers:
                title_elem = container.select_one(source['selectors']['title'])
                if title_elem:
                    items.append({
                        'title': title_elem.get_text().strip(),
                        'link': title_elem['href'] if title_elem.has_attr('href') else source['url'],
                        'source': source['name'],
                        'published': '',
                        'summary': ''
                    })
            return items
        except Exception as e:
            print(f"Error fetching web content {source['name']}: {e}")
            return []
    
    def crawl_all(self):
        """抓取所有源"""
        all_items = []
        
        for source in self.config['sources']:
            print(f"正在抓取: {source['name']}")
            
            if source['type'] == 'rss':
                items = self.fetch_rss(source)
            elif source['type'] == 'api':
                items = self.fetch_hacker_news(source)
            elif source['type'] == 'web':
                items = self.fetch_web_content(source)
            else:
                items = []
            
            all_items.extend(items)
            time.sleep(1)  # 礼貌延迟
        
        return all_items

if __name__ == "__main__":
    crawler = AIGCCrawler()
    items = crawler.crawl_all()
    print(f"共抓取 {len(items)} 条内容")