import pytest


class  TestApi:  #定义类名
    @pytest.fixture(scope="package")
    def api_client_setup(self):
        """正确的fixture示例"""
        # 前置操作
        print("连接数据库")


        yield   # 返回给测试函数使用的对象

        # 后置操作
        print("关闭数据库")




    @pytest.mark.smoke
    # @pytest.mark.skip(reason="Skipping this test")
    def  test_api(self): #定义方法名,方法名必须为test_,测试用例就是一个函数
        print("测试用例开始执行1")
    # @pytest.mark.skipif(condition=True, reason="Skipping this test") #跳过测试用例
    def test_api2(self): #定义方法名,方法名必须为test_,测试用例就是一个函数
        print("测试用例开始执行2")
