#!/usr/bin/env python3
"""从已发布的单页抽取干净的单文件页面，产出可静态托管的 index.html。"""
import re
import sys
import urllib.request

SOURCE_URL = "https://4mqhc8gre1wjc.doubao.link/app/app_17kv5ktvks9"
TITLE = "文脉三明 · 校园文脉文创 App"


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8", "replace")


def pick_style(raw):
    for m in re.finditer(r"<style[^>]*>[\s\S]*?</style>", raw):
        block = m.group(0)
        if "--paper" in block and ".hero-band" in block:
            return block
    raise SystemExit("未找到页面样式块，抽取失败")


def pick_body(raw):
    start = raw.find('<div id="app"')
    if start < 0:
        raise SystemExit("未找到应用容器 #app，抽取失败")
    end = raw.rfind("</script>")
    if end < start:
        raise SystemExit("未找到应用脚本，抽取失败")
    return raw[start:end + len("</script>")]


def build(raw):
    style = re.sub(r'\sdata-inspector-id="[^"]*"', "", pick_style(raw))
    body = re.sub(r'\sdata-inspector-id="[^"]*"', "", pick_body(raw))
    head = (
        '<!doctype html>\n<html lang="zh-CN">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
        '<meta name="theme-color" content="#1F497D">\n'
        "<title>%s</title>\n" % TITLE
    )
    return head + style + "\n</head>\n<body>\n" + body + "\n</body>\n</html>\n"


def main():
    args = sys.argv[1:]
    src = args[0] if args else None
    dst = args[1] if len(args) > 1 else "index.html"
    raw = open(src, encoding="utf-8", errors="replace").read() if src else fetch(SOURCE_URL)
    html = build(raw)
    with open(dst, "w", encoding="utf-8") as f:
        f.write(html)
    print("built %s (%d bytes)" % (dst, len(html.encode("utf-8"))))


if __name__ == "__main__":
    main()
