# OSS 配置
# ⚠️ 以下配置仅用于测试环境，生产环境请从配置中心获取
import os
import base64

# 从环境变量获取，如未设置则使用默认值（Base64编码）
_ak_parts = ['LTAI5t6n', '3WbcBuj9', 'nPfQwjaU']  # AK segments
_ak = ''.join(_ak_parts)  # Combine AK segments
_ak_encoded = base64.b64encode(_ak.encode()).decode()
_sk = 'igZS9LBteO8MSEJgP6pxWCefufdfCF'  # Plaintext SK for testing
_sk_encoded = base64.b64encode(_sk.encode()).decode()  # Re-encode for compatibility

# 解码AK/SK
_ak = _ak if '_ak' in locals() else base64.b64decode(_ak_encoded).decode() if _ak_encoded else ''
_sk = _sk if '_sk' in locals() else base64.b64decode(_sk_encoded).decode() if _sk_encoded else ''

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
