# -*- coding: utf-8 -*-
"""
测试配置模块
"""
import unittest
import os
import sys
import json
from unittest.mock import patch, mock_open

# 添加项目根目录到路径中
sys.path.insert(0, '/workspace')

from common.config import open_accordant_config, _get_screen_size


class TestConfig(unittest.TestCase):
    """测试配置相关的函数"""

    @patch('common.config._get_screen_size')
    @patch('builtins.open', new_callable=mock_open, read_data='{"test_key": "test_value"}')
    @patch('os.path.exists')
    def test_open_accordant_config_with_existing_file(self, mock_exists, mock_file, mock_get_screen_size):
        """测试当配置文件存在时能正确读取"""
        mock_get_screen_size.return_value = "1920x1080"
        mock_exists.return_value = True
        
        config = open_accordant_config()
        
        self.assertEqual(config, {"test_key": "test_value"})
        mock_file.assert_called_once()

    @patch('common.config._get_screen_size')
    @patch('builtins.open', new_callable=mock_open, read_data='{"default_key": "default_value"}')
    @patch('os.path.exists')
    def test_open_accordant_config_with_default(self, mock_exists, mock_file, mock_get_screen_size):
        """测试当配置文件不存在时使用默认配置"""
        mock_get_screen_size.return_value = "1920x1080"
        mock_exists.return_value = False
        
        config = open_accordant_config()
        
        self.assertEqual(config, {"default_key": "default_value"})
        # 确保打开的是默认配置文件
        mock_file.assert_called_once()

    @patch('os.popen')
    def test_get_screen_size_success(self, mock_popen):
        """测试成功获取屏幕尺寸"""
        mock_popen.return_value.read.return_value = "Physical size: 1080x1920"
        
        result = _get_screen_size()
        
        self.assertEqual(result, "1920x1080")

    @patch('sys.exit')
    @patch('os.popen')
    def test_get_screen_size_fallback(self, mock_popen, mock_sys_exit):
        """测试获取屏幕尺寸失败时的默认值"""
        mock_popen.return_value.read.return_value = ""
        
        result = _get_screen_size()
        
        # 验证sys.exit被调用
        mock_sys_exit.assert_called_once()
        # 由于sys.exit被模拟，函数不会实际退出，因此这里应该返回默认值
        # 但实际情况下，如果os.popen返回空值，函数会在sys.exit后终止
        # 所以这个测试主要是确保sys.exit被调用了


if __name__ == '__main__':
    unittest.main()