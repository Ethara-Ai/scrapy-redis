from datetime import datetime

from scrapy.statscollectors import StatsCollector

from .connection import from_settings as redis_from_settings
from .defaults import SCHEDULER_PERSIST, STATS_KEY
from .utils import convert_bytes_to_str


class RedisStatsCollector(StatsCollector):
    """
    Stats Collector based on Redis
    """

    def __init__(self, crawler, spider=None):
        super().__init__(crawler)
        self.server = redis_from_settings(crawler.settings)
        self.spider = spider
        self.spider_name = spider.name if spider else crawler.spidercls.name
        self.stats_key = crawler.settings.get("STATS_KEY", STATS_KEY)
        self.persist = crawler.settings.get("SCHEDULER_PERSIST", SCHEDULER_PERSIST)

    def _get_key(self, spider=None):
        """Return the hash name of stats"""
        pass



    def get_value(self, key, default=None, spider=None):
        """Return the value of hash stats"""
        pass

    def get_stats(self, spider=None):
        """Return the all of the values of hash stats"""
        pass

    def set_value(self, key, value, spider=None):
        """Set the value according to hash key of stats"""
        pass

    def set_stats(self, stats, spider=None):
        """Set all the hash stats"""
        pass

    def inc_value(self, key, count=1, start=0, spider=None):
        """Set increment of value according to key"""
        pass

    def max_value(self, key, value, spider=None):
        """Set max value between current and new value"""
        pass

    def min_value(self, key, value, spider=None):
        """Set min value between current and new value"""
        pass

    def clear_stats(self, spider=None):
        """Clear all the hash stats"""
        pass

    def open_spider(self, spider):
        """Set spider to self"""
        pass

    def close_spider(self, spider, reason):
        """Clear spider and clear stats"""
        pass
