from pathlib import Path
from jumiascraper.items import JumiaScraperItem
import scrapy


class ProductSpider(scrapy.Spider):
    name = "products"

    start_urls = [
        "https://www.jumia.com.ng/mlp-xiaomi-store/"
    ]

    def parse(self, response):
        product_articles = response.css('article.prd._fb.col.c-prd')

        for product in product_articles:
            name = product.css('div.info h3.name::text').get()
            
            new_price = product.css('div.info div.prc::text').get()
            
            old_price = product.css("div.info div.s-prc-w div.old::text").get()
            
            discount = product.css('div.info div.s-prc-w div.bdg._dsct._sm::text').get()

            relative_url = product.css('a.core::attr(href)').get()
            
            full_url = response.urljoin(relative_url)

            # Clean up the extracted data
            name = name.strip() if name else None
            new_price = new_price.strip() if new_price else None
            old_price = old_price.strip() if old_price else None
            discount = discount.strip() if discount else None

            yield JumiaScraperItem(name=name, new_price=new_price,
                                   old_price=old_price, discount=discount,
                                   url= full_url)