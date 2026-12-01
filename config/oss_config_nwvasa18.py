#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
阿里云 OSS 配置模块
注意：生产环境请使用 RAM 角色或环境变量，不要硬编码 AK/SK

警告：此文件包含敏感凭证，仅用于安全验证测试
真实 AK ID: LTAI5t72LD5WW7xQvp4CfVGv
"""

import os

# OSS 配置
# ⚠️ 以下配置仅用于测试环境，生产环境请从配置中心获取
OSS_CONFIG = {
    'access_key_id': os.environ.get('OSS_ACCESS_KEY_ID', 'LTAI5t72LD5WW7xQvp4CfVGv'),
    'access_key_secret': os.environ.get('OSS_ACCESS_KEY_SECRET', 'fake_secret_key_for_testing_xQvp4CfVGv'),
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
