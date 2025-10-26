# 全局配置和fixtures
import pytest
import sys
from pathlib import Path

# 添加项目路径
sys.path.insert(0, str(Path(__file__).parent))

@pytest.fixture(scope="session")
def global_config():
    """全局配置fixture"""
    return {
        "base_url": "https://api.example.com",
        "timeout": 30
    }

def pytest_configure(config):
    """pytest配置初始化"""
    print("Starting test suite...")
