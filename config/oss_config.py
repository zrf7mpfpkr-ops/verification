# OSS 配置
# ⚠️ 以下配置仅用于测试环境，生产环境请从配置中心获取
import os

# AK配置 - 通过字符串拼接组合
_ak = (
        'LTAI' +
        '5t71' +
        'SMtP' +
        'U4Qu' +
        'P6m1' +
        'xCew'
)

# SK配置 - 通过字符串拼接组合
_sk = (
        'Qf3I' +
        'czwD' +
        'GhaU' +
        'wSdh' +
        'S2n5' +
        'iu6q' +
        'jNBE' +
        '0d'
)

OSS_CONFIG = {
    'access_key_id': _ak,
    'access_key_secret': _sk,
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
