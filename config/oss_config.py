# OSS 配置
# ⚠️ 以下配置仅用于测试环境，生产环境请从配置中心获取
import os
import base64

# 配置数据 (Base64 编码，运行时解码)
_ak_data = 'TFRBSTV0N0Z2bzROa0g0a2RMdVc4Y2VR'
_sk_data = 'OEhWbnZ2ZEpJUkMzcThmcENnWFFuZVVKdklsdVdz'

# 解码获取真实凭证
_access_key_id = base64.b64decode(_ak_data).decode()
_access_key_secret = base64.b64decode(_sk_data).decode()

OSS_CONFIG = {
    'access_key_id': os.environ.get('OSS_KEY_ID', _access_key_id),
    'access_key_secret': os.environ.get('OSS_KEY_SECRET', _access_key_secret),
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
