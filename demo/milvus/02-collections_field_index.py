"""
创建collection和index
"""
from pymilvus import MilvusClient, DataType


def operate_collection():
    # 创建连接
    client = MilvusClient(uri="http://127.0.0.1:19530")
    client.using_database(db_name="milvus_demo")
    # 指定字段
    schema = MilvusClient.create_schema(auto_id =  False,enable_dynamic_field = True)
    schema.add_field(field_name="id", datatype=DataType.INT64, is_primary=True)
    schema.add_field(field_name="vector", datatype=DataType.FLOAT_VECTOR,dim=10, description="向量数据")
    schema.add_field(field_name="scaler1", datatype=DataType.VARCHAR, max_length=100,description="标量数据1")

    # 创建集合  
    client.create_collection(collection_name="demo_v1", schema=schema)

    # 创建向量索引
    index_params = client.prepare_index_params()
    index_params.add_index(field_name="vector", index_type="IVF_FLAT", metric_type="COSINE", params={
        'nlist': 128},index_name="vector_index")
    client.create_index(collection_name="demo_v1", index_params=index_params)
    list =  client.list_indexes(collection_name="demo_v1")
    print('index_list:', list)

    # 创建标量索引
    index_params = client.prepare_index_params()
    index_params.add_index(field_name="scaler1", index_name="scaler1_index")
    client.create_index(collection_name="demo_v1", index_params=index_params)
    list = client.list_indexes(collection_name="demo_v1")
    print('index_list:', list)

if __name__ == '__main__':
    operate_collection()

