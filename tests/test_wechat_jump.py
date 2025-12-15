# -*- coding: utf-8 -*-
"""
测试微信跳一跳主逻辑
"""
import unittest
import sys
import os
import cv2
import numpy as np
from unittest.mock import patch, MagicMock

# 添加项目根目录到路径中
sys.path.insert(0, '/workspace')

from testable_wechat_jump import *
initialize_template()  # 初始化测试所需的模板


class TestWechatJump(unittest.TestCase):
    """测试微信跳一跳主逻辑相关的函数"""

    def setUp(self):
        """设置测试前的准备"""
        # 创建一个简单的测试图像
        self.test_img = np.zeros((480, 640, 3), dtype=np.uint8)
        # 在图像上画一个简单的模板匹配目标
        cv2.rectangle(self.test_img, (100, 100), (150, 150), (255, 255, 255), -1)

    @patch('cv2.imread')
    @patch('cv2.resize')
    @patch('cv2.matchTemplate')
    @patch('cv2.minMaxLoc')
    @patch('cv2.rectangle')
    def test_search_function(self, mock_rectangle, mock_minmaxloc, mock_matchtemplate, mock_resize, mock_imread):
        """测试搜索功能"""
        # 设置模拟返回值
        mock_matchtemplate.return_value = np.array([[1, 2], [3, 4]])
        mock_minmaxloc.return_value = (0, 1, (50, 60), (70, 80))
        mock_resize.return_value = self.test_img
        
        # 测试搜索函数
        img, x, y = search(self.test_img)  # 直接调用函数
        
        # 验证返回值
        self.assertIsInstance(x, (int, float))
        self.assertIsInstance(y, (int, float))
        # 验证 cv2.rectangle 被调用
        mock_rectangle.assert_called()

    @patch('os.system')
    @patch('datetime.datetime')
    def test_pull_screenshot(self, mock_datetime, mock_system):
        """测试拉取截图功能"""
        # 设置模拟时间
        mock_datetime.now.return_value.strftime.return_value = "123456"
        
        # 调用函数
        pull_screenshot()  # 直接调用函数
        
        # 验证系统命令被调用
        self.assertEqual(mock_system.call_count, 3)

    def test_jump_function(self):
        """测试跳跃功能"""
        with patch('os.system') as mock_system:
            # 测试不同距离的跳跃
            test_distance = 100
            expected_press_time = int(test_distance * 1.35)
            
            jump(test_distance)  # 直接调用函数，而不是 wechat_jump.jump
            
            # 验证os.system被调用，且参数中包含计算得出的按压时间
            mock_system.assert_called()
            # 检查调用参数中是否包含预期的按压时间
            args, kwargs = mock_system.call_args
            self.assertIn(str(expected_press_time), args[0])

    @patch('cv2.imread')
    @patch('cv2.resize')
    @patch('testable_wechat_jump.search')  # 完整的模块路径
    def test_update_data(self, mock_search, mock_resize, mock_imread):
        """测试更新数据功能"""
        # 设置模拟返回值
        mock_imread.return_value = self.test_img
        mock_resize.return_value = self.test_img
        mock_search.return_value = (self.test_img, 100.0, 200.0)
        
        # 由于函数会修改全局变量，我们需要在测试环境中处理
        global scale_global
        try:
            original_scale = scale_global
        except NameError:
            original_scale = 0.25  # 默认值
        scale_global = 0.25  # 使用与原文件相同的缩放比例
        
        try:
            result = update_data()  # 直接调用函数，而不是 wechat_jump.update_data
            self.assertIsNotNone(result)
        finally:
            # 恢复原始缩放比例
            scale_global = original_scale


if __name__ == '__main__':
    unittest.main()