#fixture集中管理文件
#在conftest.py中定义数据库连接，测试用例中需要用到的数据库连接，则将数据库连接定义在conftest.py中，并使用@pytest.fixture(scope="package")注解，将数据库连接定义为全局变量，在测试用例中可以直接引用。

import pytest

@pytest.fixture(scope="package")
def project_a_config():
    """项目A特定配置"""
    return {
        "project_name": "Project A",
        "api_version": "v1"
    }

@pytest.fixture(scope="function")
def setup_project_a():
    """项目A测试前置条件"""
    # 初始化操作
    print("Setting up Project A...")
    yield
    # 清理操作
    print("Tearing down Project A...")
