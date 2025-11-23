from selenium import webdriver
import pytest
import time
from lib.webui import loginAndCheck

def setup_module(module): # setup_module will be executed once for the module
    print("\n=== setup_module ===")

@pytest.mark.smoke # Marking this test class as part of the smoke test suite
class Test_WrongLogin:
    @classmethod
    def setup_class(cls): # setup_class will be executed once for the class
        print("\n=== Test_WrongLogin: setup_class ===")

    def setup_method(self, method): # setup_method will be executed before each test method
        print(f"\n--- Test_WrongLogin: setup_method for {method.__name__} ---")

    #--- Test Cases ---
    def test_ui_0001(self):
        print("\n=== Test_WrongLogin: test_ui_0001 ===")

        alert_text = loginAndCheck("wrong_user", "wrong_pass")
        assert alert_text == "登录失败，用户名或密码错误！"

    def test_ui_0002(self):
        print("\n=== Test_WrongLogin: test_ui_0002 ===")

        alert_text = loginAndCheck(None, "correct_pass")
        assert alert_text == "用户名不能为空！" # Verify alert text
    
    def test_ui_0003(self):
        print("\n=== Test_WrongLogin: test_ui_0003 ===")
        assert 3 == 3  # Pass

    # 数据驱动测试化用例
    @pytest.mark.parametrize("username,password,expected_alert", [
        (None, "some_pass", "用户名不能为空！"),
        ("some_user", None, "密码不能为空！"),
        (None, None, "用户名和密码不能为空！"),
        ("some_user", "wrong_password", "用户名或密码错误！"),
        ("wrong_user", "some_password", "用户名或密码错误！")
    ])
    def test_ui_0004_0009(self, username, password, expected_alert):
        alert_text = loginAndCheck(username, password)
        assert alert_text == expected_alert

    #--- Test Cases End---

    def teardown_method(self, method): # teardown_method will be executed after each test method
        print(f"\n--- Test_WrongLogin: teardown_method for {method.__name__} ---")

    @classmethod
    def teardown_class(cls): # teardown_class will be executed once for the class
        print("\n=== Test_WrongLogin: teardown_class ===")

def teardown_module(module): # teardown_module will be executed once for the module
    print("\n=== teardown_module ===")