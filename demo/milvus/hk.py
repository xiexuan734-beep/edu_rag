from pymilvus import MilvusClient, DataType

client = MilvusClient(uri="http://127.0.0.1:19530")

databases = client.list_databases()
def operate_db():
    # print(databases)
    client.using_database(db_name="default")

    schema = MilvusClient.create_schema(auto_id =  False,enable_dynamic_field = True)
    schema.add_field(field_name="id", datatype=DataType.INT64, is_primary=True)
    schema.add_field(field_name="vector", datatype=DataType.FLOAT_VECTOR,dim=5, description="向量数据")
    # print("创建成功")

    index_params = client.prepare_index_params()
    index_params.add_index(field_name="vector", index_type="IVF_FLAT", metric_type="COSINE", params={
        'nlist': 128},index_name="vector_index")
    # print("索引创建成功")
    client.create_collection(collection_name="demo_v1", schema=schema,index_params= index_params)
    print("collection创建成功")


def insert_entity():
    data = [
        {"id": 0, "vector": [0.3580376395471989, -0.6023495712049978, 0.18414012509913835, -0.26286205330961354,
                             0.9029438446296592], "color": "pink_8682"},
    ]
    res = client.upsert(collection_name="demo_v1", data=data)
    print(res)

def query_entity():
    res = client.search(
        collection_name='demo_v1',
        data=[[0.19886812562848388, 0.06023560599112088, 0.6976963061752597, 0.2614474506242501, 0.838729485096104]],
        limit=2,
        output_fields=['id', 'vector'],
        search_params={'metric_type': 'COSINE'},
        anns_field='vector'
    )
    print( res)

# 过滤和范围
def filter_entity():
    # 过滤
    res1 = client.search(
        collection_name='demo_v1',
        data=[[0.19886812562848388, 0.06023560599112088, 0.6976963061752597, 0.2614474506242501, 0.838729485096104]],
        limit=2,
        output_fields=['id', 'vector'],
        search_params={'metric_type': 'COSINE'},
        anns_field='id',
        filter="id like '0%'"
    )

    # 范围
    res2 = client.search(
        collection_name='demo_v1',
        data=[[0.19886812562848388, 0.06023560599112088, 0.6976963061752597, 0.2614474506242501, 0.838729485096104]],
        limit=2,
        output_fields=['id', 'vector'],
        search_params={'metric_type': 'COSINE',
                       'params': {
                           'radius': 0.4,
                           'range_filter':1
                       }
                       },
        anns_field='vector',
    )
    print('res1:', res1)
    print('res2:', res2)


if __name__ == '__main__':
    # operate_db()
    # insert_entity()
    # query_entity()
    # filter_entity()
    client.drop_collection(collection_name="demo_v1")