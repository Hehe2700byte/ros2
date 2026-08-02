import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/he2700/ros2/chapt3/topic_practice_ws/install/status_pub'
