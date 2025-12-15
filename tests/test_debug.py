# -*- coding: utf-8 -*-
"""
测试调试模块
"""
import unittest
import sys
import os
from unittest.mock import patch, MagicMock

# 添加项目根目录到路径中
sys.path.insert(0, '/workspace')

from common.debug import make_debug_dir, backup_screenshot, save_debug_screenshot, dump_device_info


class TestDebug(unittest.TestCase):
    """测试调试相关的函数"""

    @patch('os.path.isdir')
    @patch('os.mkdir')
    def test_make_debug_dir_when_not_exists(self, mock_mkdir, mock_isdir):
        """测试创建调试目录（当目录不存在时）"""
        mock_isdir.return_value = False
        
        make_debug_dir('test_dir/')
        
        mock_mkdir.assert_called_once_with('test_dir/')

    @patch('os.path.isdir')
    @patch('os.mkdir')
    def test_make_debug_dir_when_exists(self, mock_mkdir, mock_isdir):
        """测试创建调试目录（当目录已存在时）"""
        mock_isdir.return_value = True
        
        make_debug_dir('test_dir/')
        
        mock_mkdir.assert_not_called()

    @patch('common.debug.make_debug_dir')
    @patch('shutil.copy')
    def test_backup_screenshot(self, mock_copy, mock_make_dir):
        """测试备份截图功能"""
        timestamp = 123456
        screenshot_file = 'autojump.png'
        expected_dest = 'screenshot_backups/{}.png'.format(timestamp)
        
        backup_screenshot(timestamp)
        
        mock_make_dir.assert_called_once_with('screenshot_backups/')
        mock_copy.assert_called_once_with(screenshot_file, expected_dest)

    @patch('common.debug.make_debug_dir')
    @patch('PIL.ImageDraw.Draw')
    def test_save_debug_screenshot(self, mock_draw_class, mock_make_dir):
        """测试保存调试截图功能"""
        mock_img = MagicMock()
        mock_img.size = (1080, 1920)
        mock_draw_instance = MagicMock()
        mock_draw_class.return_value = mock_draw_instance
        
        timestamp = 123456
        piece_x, piece_y = 100, 200
        board_x, board_y = 300, 400
        
        save_debug_screenshot(timestamp, mock_img, piece_x, piece_y, board_x, board_y)
        
        mock_make_dir.assert_called_once_with('screenshot_backups/')
        # 检查是否调用了所有绘图方法
        self.assertTrue(mock_draw_instance.line.called)
        self.assertTrue(mock_draw_instance.ellipse.called)
        # 确保图片被保存
        mock_img.save.assert_called_once()

    @patch('os.popen')
    @patch('sys.platform', 'linux')
    @patch('sys.version', '3.8.5')
    def test_dump_device_info(self, mock_popen):
        """测试输出设备信息功能"""
        # 设置模拟的命令输出
        mock_popen.side_effect = [
            MagicMock(read=lambda: '1080x1920'),
            MagicMock(read=lambda: 'test_device'),
            MagicMock(read=lambda: '10.0'),
            MagicMock(read=lambda: '420')
        ]
        
        # 这个函数只打印信息，没有返回值，我们主要测试它不会抛出异常
        try:
            dump_device_info()
            success = True
        except Exception:
            success = False
            
        self.assertTrue(success)


if __name__ == '__main__':
    unittest.main()