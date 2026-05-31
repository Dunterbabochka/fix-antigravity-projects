# 🔧 fix_antigravity_projects.py

A small utility script that fixes the **"folder doesn't exist"** error in [Antigravity](https://antigravity.dev) project configurations on Windows.

## 🐛 Problem

Antigravity stores project configurations as JSON files in `~/.gemini/config/projects/`. On Windows, folder paths are sometimes saved using backslashes (`\`) or a raw drive letter format (e.g. `D:\MyProject`) instead of the proper `file:///` URI format (e.g. `file:///d%3A/MyProject`).

This causes Antigravity to throw a **"folder doesn't exist"** error when loading projects, even if the folder is actually present.

## ✅ What the script does

- Scans all `.json` config files in `~/.gemini/config/projects/`
- Converts any malformed `folderUri` paths to valid `file:///` URIs
- Also fixes the project `name` field if it contains a raw path
- Handles both regular folders and Git repository entries

## 🚀 Usage

```bash
python fix_antigravity_projects.py
```

No dependencies — uses only the Python standard library.

After running, **fully restart Antigravity** for the changes to take effect.

## 🖥️ Requirements

- Python 3.6+
- Windows (the bug is Windows-specific due to drive letter path formatting)

## 📄 License

MIT License

Copyright (c) 2026

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
