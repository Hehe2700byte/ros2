import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/he2700/ros2/chapt4/ws_chapt4/install/demo_python_service'
