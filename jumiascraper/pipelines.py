# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter
import sqlite3 


class JumiascraperPipeline:
    def __init__(self, db):
        self.db = db
        
    @classmethod
    def from_crawler(cls, crawler):
        return cls(
            db = crawler.settings.get('SQLITE_DB') #get db from crawler settings
        )
    
    def open_spider(self, spider):
        self.conn = sqlite3.connect(self.db)
        self.cur = self.conn.cursor()
        self.cur.execute("""
        CREATE TABLE IF NOT EXISTS jumia_products(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            new_price TEXT,
            old_price TEXT,
            discount TEXT,
            url TEXT UNIQUE
        )
    """)
        self.conn.commit()
    def process_item(self, item, spider):
        adapter= ItemAdapter(item)
        data = [ adapter.get('name'),
                adapter.get('new_price'),
                adapter.get('old_price'),
                adapter.get('discount'),
                adapter.get('url')]
        self.cur.execute('''
                         INSERT OR REPLACE INTO jumia_products(name, new_price,
                         old_price, discount, url) VALUES (?, ?, ?, ?, ?)''', data)
        return item

    def close_spider(self, spider):
        self.conn.commit()
        self.cur.close()
        self.conn.close()
        