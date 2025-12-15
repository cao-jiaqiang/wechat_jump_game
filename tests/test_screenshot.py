# -*- coding: utf-8 -*-
"""
测试截图模块
"""
import unittest
import sys
from unittest.mock import patch, MagicMock

# 添加项目根目录到路径中
sys.path.insert(0, '/workspace')

from common.screenshot import pull_screenshot, check_screenshot


class TestScreenshot(unittest.TestCase):
    """测试截图相关的函数"""

    @patch('common.screenshot.SCREENSHOT_WAY', 3)
    @patch('subprocess.Popen')
    @patch('builtins.open')
    def test_pull_screenshot_method_3(self, mock_open, mock_popen):
        """测试截图方法3（通过subprocess）"""
        mock_process = MagicMock()
        mock_process.stdout.read.return_value = b'test_image_data'
        mock_popen.return_value = mock_process
        
        # 这个函数没有返回值，我们主要测试它不会抛出异常
        try:
            pull_screenshot()
            success = True
        except Exception:
            success = False
            
        self.assertTrue(success)

    @patch('os.system')
    def test_pull_screenshot_method_0(self, mock_system):
        """测试截图方法0（直接使用os.system）"""
        # 暂时将SCREENSHOT_WAY设为0
        import common.screenshot
        original_way = common.screenshot.SCREENSHOT_WAY
        common.screenshot.SCREENSHOT_WAY = 0
        
        try:
            pull_screenshot()
            # 验证os.system被调用了两次
            self.assertEqual(mock_system.call_count, 2)
        finally:
            # 恢复原始值
            common.screenshot.SCREENSHOT_WAY = original_way

    @patch('os.path.isfile')
    @patch('os.remove')
    @patch('common.screenshot.pull_screenshot')
    @patch('PIL.Image.open')
    def test_check_screenshot(self, mock_image_open, mock_pull_screenshot, mock_remove, mock_isfile):
        """测试检查截图功能"""
        mock_isfile.return_value = True
        mock_image_open.return_value.load.return_value = None
        
        # 这个函数没有返回值，我们主要测试它不会抛出异常
        try:
            check_screenshot()
            success = True
        except Exception:
            success = False
            
        self.assertTrue(success)


if __name__ == '__main__':
    unittest.main()