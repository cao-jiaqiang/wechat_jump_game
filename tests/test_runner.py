# -*- coding: utf-8 -*-
"""
测试运行器 - 运行所有测试
"""
import unittest
import sys
import os

# 添加项目根目录到路径中
sys.path.insert(0, '/workspace')

# 导入所有测试模块
from test_config import TestConfig
from test_screenshot import TestScreenshot
from test_debug import TestDebug
from test_wechat_jump import TestWechatJump


def create_test_suite():
    """创建测试套件"""
    suite = unittest.TestSuite()
    
    # 添加所有测试类
    suite.addTest(unittest.makeSuite(TestConfig))
    suite.addTest(unittest.makeSuite(TestScreenshot))
    suite.addTest(unittest.makeSuite(TestDebug))
    suite.addTest(unittest.makeSuite(TestWechatJump))
    
    return suite


def run_all_tests():
    """运行所有测试"""
    suite = create_test_suite()
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # 返回测试结果
    return result


if __name__ == '__main__':
    print("开始运行所有测试...")
    result = run_all_tests()
    
    # 输出测试摘要
    print("\n测试摘要:")
    print(f"运行测试数: {result.testsRun}")
    print(f"失败数: {len(result.failures)}")
    print(f"错误数: {len(result.errors)}")
    print(f"成功率: {((result.testsRun - len(result.failures) - len(result.errors)) / result.testsRun * 100):.2f}%")
    
    # 如果有失败或错误，退出码为1
    if result.failures or result.errors:
        sys.exit(1)
    else:
        print("所有测试通过!")