#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""watermark.py 纯逻辑单元测试（不依赖 moviepy / 真实视频）。"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import watermark as wm  # noqa: E402


class TestParseChoice(unittest.TestCase):
    def test_空输入返回空列表(self):
        self.assertEqual(wm.parse_choice('', 5), [])
        self.assertEqual(wm.parse_choice('   ', 5), [])

    def test_单选(self):
        self.assertEqual(wm.parse_choice('2', 5), [1])

    def test_区间(self):
        self.assertEqual(wm.parse_choice('1-3', 5), [0, 1, 2])

    def test_开放区间(self):
        self.assertEqual(wm.parse_choice('5-', 8), [4, 5, 6, 7])

    def test_混合写法去重排序(self):
        self.assertEqual(
            wm.parse_choice('1,3,5-8,10-', 10),
            [0, 2, 4, 5, 6, 7, 9],
        )
        self.assertEqual(wm.parse_choice('3,1,2', 5), [0, 1, 2])

    def test_越界报错(self):
        with self.assertRaises(ValueError):
            wm.parse_choice('9', 5)
        with self.assertRaises(ValueError):
            wm.parse_choice('0', 5)
        with self.assertRaises(ValueError):
            wm.parse_choice('1-9', 5)
        with self.assertRaises(ValueError):
            wm.parse_choice('3-1', 5)


class TestParseArgs(unittest.TestCase):
    def test_默认值(self):
        args = wm.parse_args(['--src', 'videos'])
        self.assertEqual(args.src, 'videos')
        self.assertEqual(args.text, '示例水印')
        self.assertEqual(args.size, 60)
        self.assertEqual(args.left, 30)
        self.assertEqual(args.top, 100)
        self.assertEqual(args.stroke, 3)
        self.assertIsNone(args.font)

    def test_自定义值(self):
        args = wm.parse_args([
            '--src', 'videos', '--out', 'out', '--text', '角标',
            '--size', '72', '--left', '40', '--top', '90', '--stroke', '4',
        ])
        self.assertEqual(args.out, 'out')
        self.assertEqual(args.text, '角标')
        self.assertEqual(args.size, 72)
        self.assertEqual(args.left, 40)
        self.assertEqual(args.top, 90)
        self.assertEqual(args.stroke, 4)


if __name__ == '__main__':
    unittest.main()
