import redis
from redis_base.logger import logger


class RedisClient:
    def __init__(self):
        try:
            self.client = redis.StrictRedis(
                host='localhost',
                port=6379,
                password='123456',
                decode_responses=True,
            )
            logger.info("Redis 链接成功")
        except redis.RedisError as e:
            logger.error(f"Redis 链接失败: {e}")
            raise
    def set_data(self, key, value):