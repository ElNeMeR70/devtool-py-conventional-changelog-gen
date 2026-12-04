# devtool-py-conventional-changelog-gen — Conventional Commits Parser, SemVer Bumper & Markdown Changelog CLI

> Parses Conventional Commits (feat, fix, perf, breaking!), computes the exact next Semantic Version bump, and renders clean Keep-a-Changelog Markdown.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](https://www.python.org/)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-success.svg)](#)

## Overview | نظرة عامة
**EN:** Parses Conventional Commits (feat, fix, perf, breaking!), computes the exact next Semantic Version bump, and renders clean Keep-a-Changelog Markdown.

**AR (مولد سجل التغييرات الآلي وحاسبة الإصدارات من رسائل Git):** يحلل سجل التزامات Git القياسية ويحسب رقم الإصدار التالي تلقائياً ويولّد ملف CHANGELOG.md منسقاً.

## Quick Start | التشغيل السريع
```bash
git clone https://github.com/ElNeMeR70/devtool-py-conventional-changelog-gen.git
cd devtool-py-conventional-changelog-gen
python core.py --current 1.4.0 --commits "feat(ui): add light mode"
```

## Run Unit Tests | تشغيل الاختبارات
```bash
python -m unittest discover -v
```

## Author
**Eng. Mahmoud Bek ElNemer** (`@ElNeMeR70`) — [ElNeMeR Mega Hub](https://elnemer-ai.com/megahub/tool.php?name=devtool-py-conventional-changelog-gen)
