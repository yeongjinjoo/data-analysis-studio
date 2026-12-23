"""Update a public post index. Store only links, headlines, topics and dates."""
from datetime import timedelta, timezone
from email.utils import parsedate_to_datetime
from html import unescape
import json
from pathlib import Path
import re
from urllib.request import Request, urlopen
from xml.etree import ElementTree as ET

URL = "https://blog.naver.com/study_611"
SITE = "https://yeongjinjoo.github.io/data-analysis-studio/learning/"
KST = timezone(timedelta(hours=9))
TOPICS = ["신경망과 학습", "생성형 AI와 이미지", "언어 모델과 어텐션", "AI와 철학", "경영과 IT 서비스", "블로그 이야기", "새 주제"]


def topic(title, category):
    if category == "AI 대화":
        return 3
    if category in ("경영학원론", "IT 서비스관리", "CRM과 고객분석", "운영관리"):
        return 4
    if category == "블로그 입문":
        return 5
    for idx, words in [(2,"어텐션|트랜스포머|Transformer|RNN|LLM|언어모델|언어 모델|자연어|seq2seq"),
                       (1,"오토인코더|생성형|VAE|GAN|이미지 생성|디퓨전|Diffusion"),
                       (0,"신경망|머신러닝|학습|퍼셉트론|딥러닝|오차행렬")]:
        if re.search(words, title, re.I):
            return idx
    return 6


def clean(text):
    label = " ".join(unescape(text).split())
    if not label or re.search(r"(?i)@|https?://|01[016789][ -]?\d{3,4}[ -]?\d{4}|(?:sk-|up_|ghp_)\w{15,}", label):
        raise ValueError("Title requires manual review")
    return label.translate(str.maketrans("[]<>|*_" + chr(96) + "\\", "［］＜＞｜＊＿｀＼"))


def parse(xml):
    entries = {}
    for item in ET.fromstring(xml).findall("./channel/item"):
        link = item.findtext("link","").split("?")[0]
        match = re.fullmatch(re.escape(URL) + r"/(\d{8,16})",link)
        if not match:
            raise ValueError("Unexpected post URL")
        key = match.group(1)
        title = clean(item.findtext("title",""))
        category = ' '.join(item.findtext("category","").split())
        date = parsedate_to_datetime(item.findtext("pubDate")).astimezone(KST)
        entries[key] = dict(title=title, date=date.date().isoformat(), topic=topic(title,category))
    if not entries:
        raise ValueError("Empty feed")
    return entries


def refresh(xml, root=Path(".")):
    archive = root / "posts.json"
    posts = json.loads(archive.read_text(encoding="utf8")) if archive.exists() else {}
    for key, row in parse(xml).items():
        posts[key] = {**posts.get(key, {}), **row}
    ordered = sorted(posts, key=lambda key:(posts[key]["date"], int(key)), reverse=True)
    rows = [f"## 네이버 블로그 · 전체 {len(posts)}편", "",
            f"[네이버 블로그]({URL}) · [도해와 퀴즈로 읽는 AI 수업]({SITE})", "",
            "원문 제목과 발행일은 네이버 기준입니다. 각 주제 안에서는 먼저 쓴 글부터 읽을 수 있습니다.", ""]
    for idx, title in enumerate(TOPICS):
        group = [k for k in reversed(ordered) if posts[k]["topic"] == idx]
        if not group:
            continue
        rows += [f"### {title} · {len(group)}편", ""]
        for key in group:
            post = posts[key]
            name = post["title"]
            url = URL + "/" + key
            lesson = post.get("lesson")
            more = f" · [도해와 퀴즈]({SITE}{lesson}.html)" if lesson else ""
            rows.append(f"- **[{name}]({url})**{more}<br>")
            summary = post.get("summary","")
            rows.append(f"  {post['date']}" + (" · " + summary if summary else ""))
        rows.append("")
    latest = [dict(id=k,title=posts[k]["title"],date=posts[k]["date"]) for k in ordered[:5]]
    readme = root / "README.md"
    body = readme.read_text(encoding="utf8")
    start,end = "<!-- archive -->","<!-- /archive -->"
    if body.count(start)!=1 or body.count(end)!=1:
        raise ValueError("README markers missing")
    updated = body.split(start)[0]+start+"\n"+"\n".join(rows)+"\n"+end+body.split(end)[1]
    for path,data in [(archive,posts),(root/"latest.json",latest)]:
        path.write_text(json.dumps(data,ensure_ascii=False,indent=2,sort_keys=True)+"\n",encoding="utf8",newline="\n")
    readme.write_text(updated,encoding="utf8",newline="\n")


if __name__ == "__main__":
    request = Request("https://rss.blog.naver.com/study_611.xml", headers={"User-Agent":"PortfolioRSS/1.0"})
    with urlopen(request,timeout=20) as response:
        refresh(response.read(4_000_000))
