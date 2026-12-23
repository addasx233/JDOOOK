# -*- coding: utf-8 -*-
'''
new Env('天天领惊喜');
10 9 * * * jd_ttljx.py
版本：20261223
'''
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) or '.')
from _boot import run
run(__file__)
