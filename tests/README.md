# 测试说明

本项目包含针对微信跳一跳自动化脚本的单元测试。

## 测试结构

- `test_config.py` - 配置模块的单元测试
- `test_screenshot.py` - 截图模块的单元测试
- `test_debug.py` - 调试模块的单元测试
- `test_wechat_jump.py` - 主要游戏逻辑的单元测试
- `testable_wechat_jump.py` - 测试友好的主逻辑版本
- `run_all_tests.py` - 运行所有测试的脚本

## 运行测试

### 运行所有测试
```bash
cd /workspace
python run_all_tests.py
```

### 运行特定模块的测试
```bash
cd /workspace/tests
python -m unittest test_config.TestConfig -v
python -m unittest test_screenshot.TestScreenshot -v
python -m unittest test_debug.TestDebug -v
python -m unittest test_wechat_jump.TestWechatJump -v
```

### 运行单个测试
```bash
cd /workspace/tests
python -m unittest test_config.TestConfig.test_open_accordant_config_with_existing_file -v
```

## 依赖项

测试需要以下Python包：
- opencv-python
- numpy
- PIL (Pillow)

## 测试覆盖

测试覆盖了以下功能：

1. 配置文件读取和屏幕尺寸检测
2. 截图功能（多种截图方法）
3. 调试功能（备份截图、设备信息输出等）
4. 游戏逻辑（角色定位、跳跃计算等）

所有测试都使用mock来避免实际的系统调用和文件操作，确保测试的可靠性和速度。