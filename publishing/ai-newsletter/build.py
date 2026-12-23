"""Build a static issue index and one RSS feed per language."""
from collections import defaultdict
from datetime import datetime, timezone
from email.utils import format_datetime
from pathlib import Path
from html import escape
import json
import re
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parent
site = root.parents[1] / "docs" / "newsletters"
base = "https://yeongjinjoo.github.io/data-analysis-studio/newsletters/"
langs = {"ko": "한국어", "en": "English", "zh": "中文", "ja": "日本語"}
issues = defaultdict(dict)
for day, lang, title in json.loads((root / "issues.json").read_text(encoding="utf-8")):
    assert (site / day / (lang + ".html")).is_file() and lang in langs
    assert lang not in issues[day]
    issues[day][lang] = title

sections = []
for day, items in sorted(issues.items(), reverse=True):
    title = re.sub(r"^This Week in AI\s*[-–—·:]?\s*", "", items["ko"], flags=re.I)
    title = title.replace("(" + day + ")", "")
    links = "".join(f'<a href="{day}/{l}.html" lang="{l}">{langs[l]}</a>' for l in langs if l in items)
    sections.append(f'<article><time>{day}</time><h2>{escape(title)}</h2>{links}</article>')

for lang in langs:
    rss = ET.Element("rss", version="2.0")
    channel = ET.SubElement(rss, "channel")
    ET.SubElement(channel,"title").text = "This Week in AI · " + langs[lang]
    ET.SubElement(channel,"link").text = base
    ET.SubElement(channel,"description").text = "AI trend archive"
    for day, items in sorted(issues.items(), reverse=True):
        if lang not in items:
            continue
        item = ET.SubElement(channel, "item")
        ET.SubElement(item,"title").text = items[lang]
        ET.SubElement(item,"link").text = base + day + "/" + lang + ".html"
        ET.SubElement(item,"pubDate").text = format_datetime(datetime.fromisoformat(day).replace(tzinfo=timezone.utc))
    ET.ElementTree(rss).write(site / f"feed-{lang}.xml", encoding="utf-8", xml_declaration=True)

feeds = " ".join(f'<a href="feed-{lang}.xml">{langs[lang]}</a>' for lang in langs)
page = """<!doctype html><html lang="ko"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>This Week in AI · 발행 기록</title><style>
body{max-width:1020px;padding:4vw;margin:auto;background:#f5f5ef;color:#172c35;font:16px/1.55 system-ui,sans-serif;word-break:keep-all}
h1{font-size:clamp(40px,7vw,86px);font-family:Georgia,serif;letter-spacing:-.05em;margin:0}h2{font-size:20px;margin:8px 0 20px;line-height:1.42}
time,small{font-size:14px;font-weight:700;color:#087363}section{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:20px;margin:30px 0}
article{padding:22px 0;border-top:2px solid #234a54}a{display:inline-block;color:#12385a;margin:0 14px 10px 0;text-underline-offset:5px}
</style><small>YEONGJINJOO　 /　 NEWSLETTER ARCHIVE</small><h1>This Week in AI</h1>
<p>각 발행일의 자료를 보존한 기록입니다. 당시 내용과 현재 상황은 다를 수 있습니다.</p>
<section>""" + "".join(sections) + "</section>RSS　" + feeds + "</html>"
(site / "index.html").write_text(page, encoding="utf8")
print(len(issues), "issues,", sum(map(len, issues.values())), "editions")
