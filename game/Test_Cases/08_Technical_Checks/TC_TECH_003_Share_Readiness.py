"""分享前修復的回歸測試（P0 安全 + issue #9 左右滑動）。"""
import os
import re
from pathlib import Path

from django.conf import settings
from django.test import SimpleTestCase

BASE_DIR = Path(settings.BASE_DIR)


class ShareReadinessTestCase(SimpleTestCase):
    def test_secret_key_not_hardcoded_in_source(self):
        source = (BASE_DIR / "react_game" / "settings.py").read_text(encoding="utf-8")
        self.assertNotIn("django-insecure-", source)
        self.assertIn("DJANGO_SECRET_KEY", source)

    def test_debug_not_hardcoded_true(self):
        source = (BASE_DIR / "react_game" / "settings.py").read_text(encoding="utf-8")
        self.assertIsNone(re.search(r"^DEBUG = True$", source, re.MULTILINE))
        self.assertIn("DJANGO_DEBUG", source)

    def test_home_template_blocks_horizontal_swipe(self):
        template = (
            BASE_DIR / "game" / "templates" / "game" / "home.html"
        ).read_text(encoding="utf-8")
        # html 與 body 都必須鎖住橫向溢出（issue #9）
        self.assertGreaterEqual(template.count("overflow-x: hidden"), 2)
        self.assertIn("overscroll-behavior: none", template)

    def test_home_page_renders(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "overflow-x: hidden")
