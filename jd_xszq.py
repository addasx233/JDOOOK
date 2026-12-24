# -*- coding: utf-8 -*-
'''
new Env('小说赚钱');
0 20 * * * jd_xszq.py
版本：20261224
'''
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) or '.')
from _boot import run
run(__file__)
