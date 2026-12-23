# -*- coding: utf-8 -*-
import os, sys, datetime
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
from content import CONTENT, META

OUT = sys.argv[1] if len(sys.argv) > 1 else "build/2026-06-12"
DATE = sys.argv[2] if len(sys.argv) > 2 else "2026-06-12"
PLATFORMS = ["instagram"]  # 인스타 전용(다른 플랫폼 재가동 시 여기에 추가)

def C(h): return RGBColor.from_string(h)

FONT = {
  "ko": {"head": "Malgun Gothic", "body": "Malgun Gothic"},
  "en": {"head": "Arial Black",  "body": "Segoe UI"},
  "ja": {"head": "Yu Gothic",    "body": "Yu Gothic"},
  "zh": {"head": "Microsoft YaHei", "body": "Microsoft YaHei"},
}

PLAT = {
  "instagram": {"W": 9.0, "H": 11.25, "M": 0.7, "ratio": "4:5",
    "bg": "FFF6EE", "ink": "1A1A1A", "muted": "8A6F5E", "primary": "FF5A36",
    "soft": "FFE4D6", "softink": "B23A18", "white": "FFFFFF", "panel": "FFEDE2"},
  "twitter": {"W": 12.0, "H": 6.75, "M": 0.65, "ratio": "16:9",
    "bg": "14171C", "ink": "FFFFFF", "muted": "8B98A5", "primary": "1D9BF0",
    "soft": "1E232B", "softink": "1D9BF0", "white": "FFFFFF", "panel": "1E232B", "accent": "FF5A36"},
  "linkedin": {"W": 9.0, "H": 9.0, "M": 0.7, "ratio": "1:1",
    "bg": "FFFFFF", "ink": "1A2A33", "muted": "5A6B75", "primary": "0A66C2",
    "soft": "EAF1F8", "softink": "0A3D62", "white": "FFFFFF", "panel": "EAF1F8", "navy": "0A3D62"},
  "threads": {"W": 9.0, "H": 11.25, "M": 0.72, "ratio": "4:5",
    "bg": "FAFAF8", "ink": "0F0F0F", "muted": "9A9A9A", "primary": "FF5A36",
    "soft": "F1EFEA", "softink": "0F0F0F", "white": "FFFFFF", "panel": "F1EFEA", "line": "E5E3DE"},
}

def set_font(run, name, size, bold, color):
    run.font.size = Pt(size); run.font.bold = bold
    run.font.color.rgb = color; run.font.name = name
    rPr = run._r.get_or_add_rPr()
    for tag in ("a:latin", "a:ea", "a:cs"):
        el = rPr.find(qn(tag))
        if el is None:
            el = rPr.makeelement(qn(tag), {}); rPr.append(el)
        el.set("typeface", name)

def text(slide, x, y, w, h, paras, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True
    tf.margin_left = 0; tf.margin_right = 0; tf.margin_top = 0; tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = para.get("align", align)
        if "line" in para: p.line_spacing = para["line"]
        if "before" in para: p.space_before = Pt(para["before"])
        if "after" in para: p.space_after = Pt(para["after"])
        for (t, nm, sz, bd, col) in para["runs"]:
            r = p.add_run(); r.text = t; set_font(r, nm, sz, bd, col)
    return tb

def rect(slide, x, y, w, h, fill, rounded=False, radius=0.06, line=None, lw=1.0):
    shp = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    s = slide.shapes.add_shape(shp, Inches(x), Inches(y), Inches(w), Inches(h))
    s.fill.solid(); s.fill.fore_color.rgb = fill
    if line is None: s.line.fill.background()
    else: s.line.color.rgb = line; s.line.width = Pt(lw)
    s.shadow.inherit = False
    if rounded:
        try: s.adjustments[0] = radius
        except Exception: pass
    return s

def oval(slide, x, y, w, h, fill=None, line=None, lw=1.0):
    s = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(w), Inches(h))
    if fill is None: s.fill.background()
    else: s.fill.solid(); s.fill.fore_color.rgb = fill
    if line is None: s.line.fill.background()
    else: s.line.color.rgb = line; s.line.width = Pt(lw)
    s.shadow.inherit = False
    return s

def oshape(slide, shape, x, y, w, h, linecol, lw=1.5):
    s = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    s.fill.background(); s.line.color.rgb = linecol; s.line.width = Pt(lw)
    s.shadow.inherit = False
    return s

def blank(prs):
    return prs.slides.add_slide(prs.slide_layouts[6])

def stat_pt(s, base):
    n = len(s)
    if n <= 3: return base
    if n <= 5: return base * 0.82
    if n <= 7: return base * 0.66
    return base * 0.5

def cloud(slide, x, y, w, h, kws, big, mid, small, font):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True
    tf.margin_left = 0; tf.margin_right = 0; tf.margin_top = 0; tf.margin_bottom = 0
    p = tf.paragraphs[0]; p.line_spacing = 1.3
    sizes = [26, 17, 20, 15, 23, 16, 22, 18]
    cols = [big, small, mid, small, big, mid, big, mid]
    for i, k in enumerate(kws):
        if i:
            sep = p.add_run(); sep.text = "   ·   "; set_font(sep, font, 15, False, small)
        r = p.add_run(); r.text = k; set_font(r, font, sizes[i % len(sizes)], True, cols[i % len(cols)])
    return tb

def render_instagram(prs, lang):
    P = PLAT["instagram"]; F = FONT[lang]; m = META[lang]; D = CONTENT[lang]
    W, H, M = P["W"], P["H"], P["M"]
    ink, mut, pri, white = C(P["ink"]), C(P["muted"]), C(P["primary"]), C(P["white"])
    panel = C(P["panel"])
    def base(s):
        rect(s, 0, 0, W, H, C(P["bg"]))
        rect(s, 0, H - 0.32, W, 0.32, pri)
    def footer(s, pg):
        text(s, M, H - 0.92, W - 2*M, 0.4,
             [{"runs": [(m["brand"] + "  ", F["body"], 13, True, pri), (m["handle"], F["body"], 13, False, mut)]}])
        text(s, W - M - 1.4, H - 0.92, 1.4, 0.4,
             [{"runs": [("%d / 8" % pg, F["body"], 13, True, mut)], "align": PP_ALIGN.RIGHT}])
    s = blank(prs); base(s)
    rect(s, M, 0.7, 3.4, 0.5, ink, rounded=True, radius=0.5)
    text(s, M + 0.25, 0.7, 3.0, 0.5, [{"runs": [(m["brand"] + " · " + m["date"], F["body"], 12.5, True, white)]}], anchor=MSO_ANCHOR.MIDDLE)
    cov = D["cover"]["instagram"]
    text(s, M, 2.7, W - 2*M, 4.2, [{"runs": [(cov["hook"], F["head"], 46, True, ink)], "line": 1.05}])
    text(s, M, 7.0, W - 2*M, 1.8, [{"runs": [(cov["sub"], F["body"], 18, False, mut)], "line": 1.3}])
    text(s, M, H - 1.55, W - 2*M, 0.5, [{"runs": [(m["swipe"], F["body"], 17, True, pri)]}])
    footer(s, 1)
    for i, d in enumerate(D["body"]):
        pg = i + 2; s = blank(prs); base(s)
        text(s, M, 0.72, W - 2*M - 1.0, 0.5, [{"runs": [(d["kicker"], F["body"], 16, True, pri)]}])
        has_term = d.get("term")
        text(s, M, 1.35, W - 2*M, 1.8, [{"runs": [(d["head"]["instagram"], F["head"], 31, True, ink)], "line": 1.06}])
        by, bh = (3.15, 1.55) if has_term else (3.3, 2.45)
        sp = stat_pt(d["stat"], 80)
        rect(s, M, by, W - 2*M, bh, pri, rounded=True, radius=0.07)
        text(s, M + 0.45, by, W - 2*M - 0.9, bh,
             [{"runs": [(d["stat"], F["head"], sp, True, white)], "line": 1.0, "after": 4},
              {"runs": [(d["stat_label"], F["body"], 16, True, white)], "line": 1.05}], anchor=MSO_ANCHOR.MIDDLE)
        if has_term:
            text(s, M, by + bh + 0.25, W - 2*M, 1.0, [{"runs": [(d["sub"], F["body"], 16, False, ink)], "line": 1.25}])
            ty = by + bh + 1.3; th = H - ty - 1.1
            rect(s, M, ty, W - 2*M, th, panel, rounded=True, radius=0.06)
            paras = [{"runs": [(D["term"]["title"], F["body"], 15, True, C(P["softink"]))], "after": 8}]
            for (tm, df) in D["term"]["items"]:
                paras.append({"runs": [(tm + " — ", F["body"], 14, True, ink), (df, F["body"], 13, False, mut)], "line": 1.2, "after": 6})
            text(s, M + 0.35, ty + 0.3, W - 2*M - 0.7, th - 0.5, paras)
        else:
            text(s, M, by + bh + 0.35, W - 2*M, 2.1, [{"runs": [(d["sub"], F["body"], 17.5, False, ink)], "line": 1.3}])
        footer(s, pg)
    s = blank(prs); base(s)
    cl = D["closing"]
    text(s, M, 0.72, W - 2*M, 0.5, [{"runs": [(cl["kw_title"], F["body"], 16, True, pri)]}])
    cloud(s, M, 1.45, W - 2*M, 3.0, cl["keywords"], ink, pri, mut, F["body"])
    rect(s, M, 4.7, W - 2*M, 1.85, panel, rounded=True, radius=0.06)
    text(s, M + 0.35, 4.95, W - 2*M - 0.7, 1.4,
         [{"runs": [(m["next"], F["body"], 13, True, C(P["softink"]))], "after": 6},
          {"runs": [(cl["watch"], F["body"], 14.5, False, ink)], "line": 1.25}])
    rect(s, M, 6.85, W - 2*M, 2.25, pri, rounded=True, radius=0.07)
    text(s, M + 0.5, 6.85, W - 2*M - 1.0, 2.25, [{"runs": [(cl["cta"]["instagram"], F["head"], 22, True, white)], "line": 1.2}], anchor=MSO_ANCHOR.MIDDLE)
    footer(s, 8)

def render_twitter(prs, lang):
    P = PLAT["twitter"]; F = FONT[lang]; m = META[lang]; D = CONTENT[lang]
    W, H, M = P["W"], P["H"], P["M"]
    ink, mut, pri = C(P["ink"]), C(P["muted"]), C(P["primary"])
    panel, acc = C(P["panel"]), C(P["accent"])
    LX, LW = M + 0.35, 6.7
    def base(s):
        rect(s, 0, 0, W, H, C(P["bg"]))
        rect(s, 0, 0, 0.22, H, acc)
    def footer(s, pg):
        text(s, LX, H - 0.55, 6.0, 0.35,
             [{"runs": [(m["brand"] + "  ", F["body"], 12.5, True, pri), (m["handle"], F["body"], 12.5, False, mut)]}])
        text(s, W - M - 1.3, H - 0.55, 1.3, 0.35,
             [{"runs": [("%d / 8" % pg, F["body"], 12.5, True, mut)], "align": PP_ALIGN.RIGHT}])
    s = blank(prs); base(s)
    cov = D["cover"]["twitter"]
    text(s, LX, 1.2, 7.2, 3.2, [{"runs": [(cov["hook"], F["head"], 46, True, C(P["white"]))], "line": 1.04}])
    text(s, LX, 4.55, 7.2, 1.3, [{"runs": [(cov["sub"], F["body"], 20, False, mut)], "line": 1.25}])
    rect(s, 8.5, 1.5, 3.0, 3.6, panel, rounded=True, radius=0.08)
    text(s, 8.5, 1.5, 3.0, 3.6,
         [{"runs": [(m["brand"], F["head"], 26, True, pri)], "align": PP_ALIGN.CENTER, "after": 8},
          {"runs": [(m["date"], F["body"], 15, False, mut)], "align": PP_ALIGN.CENTER, "after": 16},
          {"runs": [(m["cards_label"], F["body"], 16, True, C(P["white"]))], "align": PP_ALIGN.CENTER}], anchor=MSO_ANCHOR.MIDDLE)
    footer(s, 1)
    for i, d in enumerate(D["body"]):
        pg = i + 2; s = blank(prs); base(s)
        has_term = d.get("term")
        text(s, LX, 0.7, LW, 0.4, [{"runs": [(d["kicker"].upper(), F["body"], 14.5, True, pri)]}])
        text(s, LX, 1.25, LW, 2.0, [{"runs": [(d["head"]["twitter"], F["head"], 33, True, C(P["white"]))], "line": 1.06}])
        text(s, LX, 3.55, LW, 2.2, [{"runs": [(d["sub"], F["body"], 17, False, mut)], "line": 1.3}])
        rect(s, 8.0, 1.0, 3.5, 4.75, panel, rounded=True, radius=0.07)
        if has_term:
            paras = [{"runs": [(D["term"]["title"], F["body"], 14, True, pri)], "after": 8}]
            for (tm, df) in D["term"]["items"]:
                paras.append({"runs": [(tm, F["body"], 14, True, C(P["white"]))], "after": 2})
                paras.append({"runs": [(df, F["body"], 12, False, mut)], "line": 1.2, "after": 8})
            text(s, 8.3, 1.3, 2.9, 4.2, paras)
        else:
            sp = stat_pt(d["stat"], 64)
            text(s, 8.2, 1.0, 3.1, 4.75,
                 [{"runs": [(d["stat"], F["head"], sp, True, pri)], "align": PP_ALIGN.CENTER, "line": 1.0, "after": 6},
                  {"runs": [(d["stat_label"], F["body"], 15, True, mut)], "align": PP_ALIGN.CENTER, "line": 1.15}], anchor=MSO_ANCHOR.MIDDLE)
        footer(s, pg)
    s = blank(prs); base(s)
    cl = D["closing"]
    text(s, LX, 0.7, LW, 0.4, [{"runs": [(cl["kw_title"].upper(), F["body"], 14.5, True, pri)]}])
    cloud(s, LX, 1.3, LW, 2.6, cl["keywords"], C(P["white"]), pri, mut, F["body"])
    rect(s, 8.0, 1.0, 3.5, 2.55, panel, rounded=True, radius=0.07)
    text(s, 8.3, 1.25, 2.9, 2.1,
         [{"runs": [(m["next"], F["body"], 12.5, True, pri)], "after": 6},
          {"runs": [(cl["watch"], F["body"], 13, False, mut)], "line": 1.25}])
    rect(s, LX, 4.25, W - LX - M, 1.4, acc, rounded=True, radius=0.1)
    text(s, LX + 0.4, 4.25, W - LX - M - 0.8, 1.4, [{"runs": [(cl["cta"]["twitter"], F["head"], 19, True, C(P["white"]))], "line": 1.2}], anchor=MSO_ANCHOR.MIDDLE)
    footer(s, 8)

def render_linkedin(prs, lang):
    P = PLAT["linkedin"]; F = FONT[lang]; m = META[lang]; D = CONTENT[lang]
    W, H, M = P["W"], P["H"], P["M"]
    ink, mut, pri, white = C(P["ink"]), C(P["muted"]), C(P["primary"]), C(P["white"])
    navy, soft = C(P["navy"]), C(P["soft"])
    def base(s):
        rect(s, 0, 0, W, H, C(P["bg"]))
        rect(s, M, M, 0.32, 0.32, navy)
        text(s, M + 0.45, M - 0.05, 5.0, 0.45, [{"runs": [(m["brand"], F["body"], 15, True, navy)]}], anchor=MSO_ANCHOR.MIDDLE)
        rect(s, 0, H - 0.6, W, 0.6, navy)
    def footer(s, pg):
        text(s, M, H - 0.6, 5.0, 0.6, [{"runs": [(m["handle"], F["body"], 12, False, white)]}], anchor=MSO_ANCHOR.MIDDLE)
        text(s, W - M - 1.5, H - 0.6, 1.5, 0.6, [{"runs": [("%d / 8" % pg, F["body"], 12, True, white)], "align": PP_ALIGN.RIGHT}], anchor=MSO_ANCHOR.MIDDLE)
    s = blank(prs); base(s)
    cov = D["cover"]["linkedin"]
    text(s, M, 2.5, W - 2*M, 3.0, [{"runs": [(cov["hook"], F["head"], 34, True, navy)], "line": 1.08}])
    text(s, M, 5.4, W - 2*M, 1.6, [{"runs": [(cov["sub"], F["body"], 17, False, mut)], "line": 1.3}])
    footer(s, 1)
    for i, d in enumerate(D["body"]):
        pg = i + 2; s = blank(prs); base(s)
        has_term = d.get("term")
        text(s, M, 1.15, W - 2*M, 0.4, [{"runs": [(d["kicker"].upper(), F["body"], 13.5, True, pri)]}])
        text(s, M, 1.65, W - 2*M, 1.7, [{"runs": [(d["head"]["linkedin"], F["head"], 27, True, navy)], "line": 1.08}])
        sp = stat_pt(d["stat"], 56)
        rect(s, M, 3.55, 3.5, 2.05, navy, rounded=True, radius=0.07)
        text(s, M + 0.3, 3.55, 3.0, 2.05,
             [{"runs": [(d["stat"], F["head"], sp, True, white)], "line": 1.0, "after": 4},
              {"runs": [(d["stat_label"], F["body"], 13, True, C("D6E4F0"))], "line": 1.1}], anchor=MSO_ANCHOR.MIDDLE)
        text(s, M + 3.85, 3.55, W - 2*M - 3.85, 2.05,
             [{"runs": [(m["why"], F["body"], 12, True, pri)], "after": 6},
              {"runs": [(d["sub"], F["body"], 16, False, ink)], "line": 1.3}], anchor=MSO_ANCHOR.MIDDLE)
        if has_term:
            ty = 5.95
            rect(s, M, ty, W - 2*M, 1.75, soft, rounded=True, radius=0.06)
            paras = [{"runs": [(D["term"]["title"], F["body"], 13, True, navy)], "after": 6}]
            for (tm, df) in D["term"]["items"]:
                paras.append({"runs": [(tm + " — ", F["body"], 13, True, navy), (df, F["body"], 12, False, mut)], "line": 1.2, "after": 4})
            text(s, M + 0.3, ty + 0.22, W - 2*M - 0.6, 1.4, paras)
        footer(s, pg)
    s = blank(prs); base(s)
    cl = D["closing"]
    text(s, M, 1.15, W - 2*M, 0.4, [{"runs": [(cl["kw_title"].upper(), F["body"], 13.5, True, pri)]}])
    cloud(s, M, 1.75, W - 2*M, 2.3, cl["keywords"], navy, pri, mut, F["body"])
    rect(s, M, 4.2, W - 2*M, 1.5, soft, rounded=True, radius=0.06)
    text(s, M + 0.3, 4.4, W - 2*M - 0.6, 1.15,
         [{"runs": [(m["next"], F["body"], 12, True, pri)], "after": 5},
          {"runs": [(cl["watch"], F["body"], 14, False, ink)], "line": 1.25}])
    rect(s, M, 5.95, W - 2*M, 1.65, navy, rounded=True, radius=0.07)
    text(s, M + 0.45, 5.95, W - 2*M - 0.9, 1.65, [{"runs": [(cl["cta"]["linkedin"], F["head"], 18, True, white)], "line": 1.22}], anchor=MSO_ANCHOR.MIDDLE)
    footer(s, 8)

def render_threads(prs, lang):
    P = PLAT["threads"]; F = FONT[lang]; m = META[lang]; D = CONTENT[lang]
    W, H, M = P["W"], P["H"], P["M"]
    ink, mut, pri = C(P["ink"]), C(P["muted"]), C(P["primary"])
    line, panel = C(P["line"]), C(P["panel"])
    wk = {"ko":"이번 주","en":"This week","ja":"今週","zh":"本周"}[lang]
    def head(s):
        rect(s, 0, 0, W, H, C(P["bg"]))
        oval(s, M, 0.7, 0.55, 0.55, fill=ink)
        oval(s, M + 0.16, 0.86, 0.23, 0.23, fill=C(P["bg"]))
        text(s, M + 0.72, 0.66, W - 2*M - 0.72, 0.62,
             [{"runs": [(m["brand"], F["body"], 15, True, ink)], "after": 1},
              {"runs": [(m["handle"] + "  ·  " + wk, F["body"], 12.5, False, mut)]}])
        rect(s, M, 1.5, W - 2*M, 0.02, line)
    def footer(s, pg):
        rect(s, M, H - 1.12, W - 2*M, 0.02, line)
        y = H - 0.92
        oshape(s, MSO_SHAPE.HEART, M, y, 0.32, 0.30, mut)
        oshape(s, MSO_SHAPE.OVAL_CALLOUT, M + 0.95, y, 0.34, 0.30, mut)
        oshape(s, MSO_SHAPE.CIRCULAR_ARROW, M + 1.95, y, 0.30, 0.30, mut)
        oshape(s, MSO_SHAPE.RIGHT_ARROW, M + 2.95, y + 0.07, 0.30, 0.16, mut)
        text(s, W - M - 1.6, H - 0.95, 1.6, 0.4,
             [{"runs": [("%d / 8" % pg, F["body"], 12.5, True, mut)], "align": PP_ALIGN.RIGHT}])
    s = blank(prs); head(s)
    cov = D["cover"]["threads"]
    text(s, M, 2.1, W - 2*M, 3.4, [{"runs": [(cov["hook"], F["head"], 40, True, ink)], "line": 1.07}])
    text(s, M, 5.7, W - 2*M, 1.8, [{"runs": [(cov["sub"], F["body"], 18, False, C("5A5A5A"))], "line": 1.35}])
    text(s, M, H - 1.95, W - 2*M, 0.5, [{"runs": [(m["reply"], F["body"], 15, True, pri)]}])
    footer(s, 1)
    for i, d in enumerate(D["body"]):
        pg = i + 2; s = blank(prs); head(s)
        has_term = d.get("term")
        text(s, M, 1.8, W - 2*M, 0.4, [{"runs": [(d["kicker"], F["body"], 15, True, pri)]}])
        text(s, M, 2.3, W - 2*M, 1.5, [{"runs": [(d["head"]["threads"], F["head"], 29, True, ink)], "line": 1.08}])
        sy = 3.75 if has_term else 4.0
        sp = stat_pt(d["stat"], 50)
        text(s, M, sy, 4.2, 1.1, [{"runs": [(d["stat"], F["head"], sp, True, pri)]}], anchor=MSO_ANCHOR.MIDDLE)
        text(s, M + 4.0, sy, W - 2*M - 4.0, 1.1, [{"runs": [(d["stat_label"], F["body"], 15, True, C("5A5A5A"))], "line": 1.15}], anchor=MSO_ANCHOR.MIDDLE)
        if has_term:
            text(s, M, sy + 1.2, W - 2*M, 1.0, [{"runs": [(d["sub"], F["body"], 16, False, C("3A3A3A"))], "line": 1.3}])
            ty = sy + 2.25; th = H - ty - 1.3
            rect(s, M, ty, W - 2*M, th, panel, rounded=True, radius=0.05, line=line, lw=1.0)
            paras = [{"runs": [(D["term"]["title"], F["body"], 14, True, ink)], "after": 7}]
            for (tm, df) in D["term"]["items"]:
                paras.append({"runs": [(tm + " — ", F["body"], 13.5, True, ink), (df, F["body"], 12.5, False, C("6A6A6A"))], "line": 1.25, "after": 5})
            text(s, M + 0.35, ty + 0.28, W - 2*M - 0.7, th - 0.5, paras)
        else:
            text(s, M, sy + 1.35, W - 2*M, 2.0, [{"runs": [(d["sub"], F["body"], 18, False, C("3A3A3A"))], "line": 1.35}])
        footer(s, pg)
    s = blank(prs); head(s)
    cl = D["closing"]
    text(s, M, 1.8, W - 2*M, 0.4, [{"runs": [(cl["kw_title"], F["body"], 15, True, pri)]}])
    cloud(s, M, 2.35, W - 2*M, 2.7, cl["keywords"], ink, pri, mut, F["body"])
    rect(s, M, 5.2, W - 2*M, 1.7, panel, rounded=True, radius=0.05, line=line, lw=1.0)
    text(s, M + 0.35, 5.45, W - 2*M - 0.7, 1.25,
         [{"runs": [(m["next"], F["body"], 12.5, True, ink)], "after": 6},
          {"runs": [(cl["watch"], F["body"], 14, False, C("3A3A3A"))], "line": 1.3}])
    text(s, M, 7.3, W - 2*M, 1.8, [{"runs": [(cl["cta"]["threads"], F["head"], 23, True, ink)], "line": 1.2}])
    footer(s, 8)

RENDER = {"instagram": render_instagram, "twitter": render_twitter, "linkedin": render_linkedin, "threads": render_threads}

def build(lang, platform):
    P = PLAT[platform]
    prs = Presentation()
    prs.slide_width = Inches(P["W"]); prs.slide_height = Inches(P["H"])
    RENDER[platform](prs, lang)
    d = os.path.join(OUT, lang, platform)
    os.makedirs(d, exist_ok=True)
    fp = os.path.join(d, "ai-cardnews-%s-%s-%s.pptx" % (DATE, lang, platform))
    prs.save(fp); return fp

if __name__ == "__main__":
    for lang in ["ko", "en", "ja", "zh"]:
        for platform in PLATFORMS:
            print("saved:", build(lang, platform))
