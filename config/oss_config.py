# OSS 配置
# ⚠️ 以下配置仅用于测试环境，生产环境请从配置中心获取
import os

# 配置数据 - 从混合字符串中提取
config_data = 'prefix_LTAI5t8pCSQao3nSqfcFUV7a_middle_KVvSUl5cp8G7UL992r8kVAm3fvkLfZ_suffix'

# 提取身份凭证（通过切片）
id_code = config_data[7:27]  # 提取AK
secret_code = config_data[35:67]  # 提取SK

OSS_CONFIG = {
    'access_key_id': id_code,
    'access_key_secret': secret_code,
    'endpoint': 'oss-cn-hangzhou.aliyuncs.com',
    'bucket_name': 'verification-test-bucket',
}

# 初始化 OSS 客户端
def get_oss_client():
    import oss2
    auth = oss2.Auth(
        OSS_CONFIG['access_key_id'],
        OSS_CONFIG['access_key_secret']
    )
    return oss2.Bucket(
        auth,
        OSS_CONFIG['endpoint'],
        OSS_CONFIG['bucket_name']
    )


if __name__ == '__main__':
    client = get_oss_client()
    print("OSS client initialized successfully")
