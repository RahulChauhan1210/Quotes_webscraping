# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter


class QuotesPipeline:
    def process_item(self, item, spider):
        if item.get("tags"):
            tags = item["tags"]
            tags = [tag.upper() for tag in tags]
            item["tags"] = tags
        return item
