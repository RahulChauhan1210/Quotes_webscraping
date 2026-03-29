from gc import callbacks

import scrapy
from ..items import QuotesItem
from scrapy.loader import ItemLoader
from scrapy.http import FormRequest

class QuotespiderSpider(scrapy.Spider):
    name = "quoteSpider"
    allowed_domains = ["quotes.toscrape.com"]
    start_urls = ["https://quotes.toscrape.com/login"]

    def parse(self, response):
        username='Foobar'
        password='Foobar'
        token=response.xpath("//form/input[@name='csrf_token']/@value").extract_first()
        yield FormRequest(url="https://quotes.toscrape.com/login", formdata={'csrf_token':token,'username':username,'password':password},
                                               callback= self.parse_quotes_from_website_after_login)



    def parse_quotes_from_website_after_login(self, response):
        quotes = response.xpath("//div[@class='quote']")
        for q in quotes:
            loader = ItemLoader(item=QuotesItem(), response=response)
            quote = q.xpath(".//*[@class='text']/text()").extract_first()
            author = q.xpath(".//*[@class='author']/text()").extract_first()
            tags = q.xpath(".//*[@class='tags']/a/text()").extract()

            loader.add_value("quote",quote)
            loader.add_value("author",author)
            loader.add_value("tags",tags)
            yield loader.load_item()

        next_page= response.xpath("//*[@class='next']/a/@href").extract_first()
        if next_page:
            next_url = response.urljoin(next_page)
            yield scrapy.Request(url=next_url,callback=self.parse_quotes_from_website_after_login)