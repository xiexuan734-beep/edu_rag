import logging
import os

log_dir = os.path.dirname(os.path.abspath(__file__))
print(log_dir)
log_file = os.path.join(log_dir, 'app.log')

# 配置日志，输出到文件
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    filename=log_file,  # 日志文件路径
    filemode='a',      # 'a'表示追加，'w'表示覆盖
    encoding='utf-8'
)

# 获取日志记录器
logger = logging.getLogger("Example3")

# 记录日志
logger.info("程序启动")
logger.warning("内存使用率较高")
logger.error("无法连接数据库")