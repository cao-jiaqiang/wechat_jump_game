#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
运行所有测试的脚本
"""
import unittest
import sys
import os

# 添加项目根目录到路径中
sys.path.insert(0, '/workspace')

def create_test_suite():
    """创建包含所有测试的测试套件"""
    # 自动发现并加载所有测试
    loader = unittest.TestLoader()
    start_dir = '/workspace/tests'
    suite = loader.discover(start_dir, pattern='test_*.py')
    return suite

def run_all_tests():
    """运行所有测试"""
    print("开始运行所有测试...")
    print("=" * 50)
    
    suite = create_test_suite()
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    print("\n" + "=" * 50)
    print("测试摘要:")
    print(f"运行测试数: {result.testsRun}")
    print(f"失败数: {len(result.failures)}")
    print(f"错误数: {len(result.errors)}")
    if result.testsRun > 0:
        success_rate = ((result.testsRun - len(result.failures) - len(result.errors)) / result.testsRun * 100)
        print(f"成功率: {success_rate:.2f}%")
    
    # 如果有失败或错误，返回False
    return len(result.failures) == 0 and len(result.errors) == 0

if __name__ == '__main__':
    success = run_all_tests()
    
    if not success:
        print("\n一些测试失败或出现错误。")
        sys.exit(1)
    else:
        print("\n所有测试通过！")
        sys.exit(0)