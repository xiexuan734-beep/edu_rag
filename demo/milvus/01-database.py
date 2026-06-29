from pymilvus import MilvusClient


def operate_db():
    # 创建连接
    client = MilvusClient(uri="http://127.0.0.1:19530")
    # 获取数据库列表
    database = client.list_databases()
    print(database)
    # 判断是否存在要创建的数据库
    if 'milvus_demo' not in database:
        client.create_database('milvus_demo')
        print('创建数据库成功')
    # 不存在则创建
    else:
    # 存在直接调用
        print('数据库已存在')
        client.using_database(db_name = 'milvus_demo')
        return  client

if __name__ == '__main__':
    operate_db()