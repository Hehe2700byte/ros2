import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/he2700/chapt2/chapt2_ws/install/demo_python_pkg'
