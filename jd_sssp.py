# -*- coding: utf-8 -*-
'''
new Env('刷视频');
0 21 * * * jd_sssp.py
版本：20261223
'''
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) or '.')
from _boot import run
run(__file__)
